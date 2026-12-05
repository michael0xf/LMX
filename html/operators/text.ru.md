# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

Группа: `text`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Ryū | [Справка](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/core_helpers_ryu.lm3) | [Каталог](../../docs/core_catalog/catalog/core_helpers_ryu.lmx) |
| tiny-regex-c | [Справка](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx) |
| LibWapcaplet | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| utf8.h | [Справка](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_paths_utf8.lm3) | [Каталог](../../docs/core_catalog/catalog/text_paths_utf8.lmx) |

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

- [`text\SDL_GUIDToString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4967) — Получить строковое представление `SDL_GUID` в ASCII.
- [`text\SDL_GetPreferredLocales`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5261) — Получить предпочитаемую пользователем локаль.
- [`text\SDL_StringToGUID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6046) — Преобразовать строку GUID в структуру `SDL_GUID`.
- [`text\SDL_strlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6357) — Получить длину строки как `strlen()` без зависимости от стандартного runtime C.
- [`text\SDL_strlwr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6358) — Перевести строку в нижний регистр.
- [`text\SDL_strnlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6362) — Получить ограниченную длину строки как `strnlen()` без зависимости от стандартного runtime C.
- [`text\SDL_strnstr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6363) — Найти первое вхождение подстроки, проверяя не более `n` байтов.
- [`text\SDL_strpbrk`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6364) — Найти первое вхождение любого символа из `breakset` и вернуть указатель на него.
- [`text\SDL_strrev`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6366) — Развернуть содержимое строки.
- [`text\SDL_strupr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6376) — Перевести строку в верхний регистр.
- [`text\apr_cstr_atoui`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L293) — Прочитать беззнаковое 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_atoui64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L294) — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_count_newlines`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L297)
- [`text\apr_cstr_skip_prefix`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L301) — Пропустить префикс `prefix` в строке `str` с завершающим NUL и вернуть указатель на следующий символ.
- [`text\apr_filepath_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L400)
- [`text\apr_off_t_toa`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L487) — Преобразовать `apr_off_t` в строку, выделенную из пула.
- [`text\apr_strfsize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L763) — Представить размер `apr_off_t` компактной строкой из четырёх символов: байты, K, M, T и т. д.; единицы растут в 2^10, а не в 10^3 раз.
- [`text\gb_str_has_prefix`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L621)
- [`text\gb_str_has_suffix`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L622)
- [`text\gb_str_to_f32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L623)
- [`text\gb_str_to_f64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L624)
- [`text\gb_str_to_i64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L625)
- [`text\gb_str_to_u64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L627)
- [`text\gb_string_capacity`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L639)
- [`text\gb_string_clear`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L640)
- [`text\gb_string_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L642)
- [`text\gb_string_length`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L643)
- [`text\gb_string_make`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L644)
- [`text\gb_string_make_length`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L645)
- [`text\gb_string_make_reserve`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L646)
- [`text\gb_string_set`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L648)
- [`text\gb_strlen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L652)
- [`text\gb_strnlen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L655)
- [`text\gb_strrev`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L656)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L101)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L104)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L107)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L108)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L109)
- [`text\lwc_intern_string`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L44)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L46)
- [`text\lwc_string_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L52) — Уничтожить `lwc_string`, на которую не осталось ссылок.
- [`text\lwc_string_ref`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L57)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx)

<a id="purpose-classification"></a>
## Классы символов и регистр

- [`text\SDL_isalnum`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6272) — Проверить, является ли символ буквой или цифрой.
- [`text\SDL_isalpha`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6273) — Проверить, является ли символ буквой.
- [`text\SDL_isblank`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6274) — Проверить, является ли символ пробелом или табуляцией.
- [`text\SDL_iscntrl`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6275) — Проверить, является ли символ управляющим.
- [`text\SDL_isdigit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6276) — Проверить, является ли символ цифрой.
- [`text\SDL_isgraph`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6277) — Проверить, является ли символ печатным и отличным от пробела.
- [`text\SDL_islower`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6280) — Проверить, относится ли символ к нижнему регистру.
- [`text\SDL_isprint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6283) — Проверить, является ли символ печатным.
- [`text\SDL_ispunct`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6284) — Проверить, является ли символ знаком пунктуации.
- [`text\SDL_isspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6285) — Проверить, является ли символ пробельным.
- [`text\SDL_isupper`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6286) — Проверить, относится ли символ к верхнему регистру.
- [`text\SDL_isxdigit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6287) — Проверить, является ли символ шестнадцатеричной цифрой.
- [`text\SDL_strcasestr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6348) — Найти первое вхождение подстроки в строке UTF-8 без учёта регистра.
- [`text\SDL_tolower`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6380) — Перевести английские буквы нижнего диапазона ASCII в нижний регистр.
- [`text\SDL_toupper`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6381) — Перевести английские буквы нижнего диапазона ASCII в верхний регистр.
- [`text\apr_collapse_spaces`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L285) — Удалить из строки все пробельные символы.
- [`text\gb_str_to_lower`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L626)
- [`text\gb_str_to_upper`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L628)
- [`text\gb_string_available_space`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L638)
- [`text\gb_string_make_space_for`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L647)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L57)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L58)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L59)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L60)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L61)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L62)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L63)
- [`text\lmx_ea_islower`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L64)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L65)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L66)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L67)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L68)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L81)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L117)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L118)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L119)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L48) — Получить хеш содержимого строки без учёта регистра.
- [`text\lwc_string_tolower`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L58) — Получить вариант `lwc_string` в нижнем регистре.

<a id="purpose-comparison"></a>
## Сравнение и поиск

- [`text\SDL_strcasecmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6347) — Сравнить две строки UTF-8 с завершающим нулём без учёта регистра.
- [`text\SDL_strchr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6349) — Найти первое вхождение указанного байта в строке.
- [`text\SDL_strcmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6350) — Сравнить две строки UTF-8 с завершающим нулём.
- [`text\SDL_strncasecmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6359) — Сравнить две строки UTF-8 без учёта регистра в пределах указанного числа байтов.
- [`text\SDL_strncmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6360) — Сравнить две строки UTF-8 в пределах указанного числа байтов.
- [`text\SDL_strrchr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6365) — Найти последнее вхождение указанного байта в строке.
- [`text\SDL_strstr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6367) — Найти первое вхождение указанной подстроки.
- [`text\apr_cstr_casecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L295) — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- [`text\apr_cstr_casecmpn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L296) — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- [`text\apr_cstr_match_glob_list`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L299)
- [`text\apr_cstr_match_list`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L300)
- [`text\apr_fnmatch`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L403) — Сопоставить строку с шаблоном: вернуть `APR_SUCCESS` при совпадении и `APR_FNM_NOMATCH` в противном случае.
- [`text\apr_fnmatch_test`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L404) — Проверить, является ли заданный шаблон регулярным выражением.
- [`text\apr_match_glob`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L477) — Найти в каталоге все файлы, соответствующие шаблону.
- [`text\apr_strnatcasecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L765) — Сравнить две строки в естественном порядке без учёта регистра.
- [`text\apr_strnatcmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L766) — Сравнить две строки в естественном порядке.
- [`text\gb_strcmp`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L629)
- [`text\gb_string_are_equal`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L637)
- [`text\gb_strncmp`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L653)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L98)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L99)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L100)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L102)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L105)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L110)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L111)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L112)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L50) — Сравнить две интернированные строки без учёта регистра.
- [`text\re_compile`](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx#L41)
- [`text\re_match`](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx#L42)
- [`text\re_matchp`](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx#L43)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx)

<a id="purpose-editing"></a>
## Копирование, соединение и изменение

- [`text\SDL_strdup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6352) — Выделить копию строки.
- [`text\SDL_strlcat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6354)
- [`text\SDL_strlcpy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6356)
- [`text\SDL_strndup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6361) — Выделить копию строки длиной не более `n` символов.
- [`text\apr_cpystrn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L286) — При `dst_size > 0` скопировать из `src` в `dst` не более `dst_size - 1` байтов до первого `NUL` и завершить результат `NUL`; при `dst_size == 0` ничего не записывать.
- [`text\apr_cstr_split_append`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L303) — Разделить строку как `apr_cstr_split()`, добавив элементы в существующий массив.
- [`text\apr_pmemdup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L549) — Скопировать блок памяти.
- [`text\apr_pstrcat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L653) — Соединить несколько строк, выделив память из пула.
- [`text\apr_pstrcatv`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L654) — Соединить строки, заданные вектором в стиле `writev`.
- [`text\apr_pstrdup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L655) — Скопировать строку в память, выделенную из пула.
- [`text\apr_pstrmemdup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L656) — Создать строку с завершающим нулём, скопировав последовательность символов и добавив нулевой байт.
- [`text\apr_pstrndup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L657) — Скопировать не более `n` символов строки в память из пула и завершить новую строку `NUL`.
- [`text\gb_str_concat`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L620)
- [`text\gb_strcpy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L630)
- [`text\gb_string_allocation_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L631)
- [`text\gb_string_append`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L632)
- [`text\gb_string_append_fmt`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L633)
- [`text\gb_string_append_length`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L634)
- [`text\gb_string_appendc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L636)
- [`text\gb_string_duplicate`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L641)
- [`text\gb_string_trim`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L649)
- [`text\gb_string_trim_space`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L650)
- [`text\gb_strlcpy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L651)
- [`text\gb_strncpy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L654)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L103)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L106)
- [`text\lwc_intern_substring`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L45)

<a id="purpose-tokenization"></a>
## Разделение и разбор

- [`text\apr_cstr_split`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L302) — Разбить вход на подстроки, используя любой символ из `sep` как разделитель.
- [`text\apr_cstr_tokenize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L306) — Получить следующий токен из `*str`, используя любой символ из `sep` как разделитель.
- [`text\apr_escape_echo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L334) — Экранировать управляющие символы строки как команда оболочки `echo`.
- [`text\apr_escape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L335) — Заменить специальные символы строки сущностями.
- [`text\apr_escape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L336) — Преобразовать двоичные данные в шестнадцатеричную запись.
- [`text\apr_escape_ldap`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L337) — Экранировать двоичные данные по правилам LDAP.
- [`text\apr_escape_path`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L338) — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы.
- [`text\apr_escape_path_segment`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L339) — Экранировать сегмент пути по RFC1808.
- [`text\apr_escape_shell`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L340) — Экранировать строку для shell.
- [`text\apr_escape_urlencoded`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L341) — Закодировать строку для формы HTML в формате URL.
- [`text\apr_getopt`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L410) — Разобрать параметры, подготовленные `apr_getopt_init()`.
- [`text\apr_getopt_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L412) — Подготовить аргументы для разбора через `apr_getopt()`.
- [`text\apr_getopt_long`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L413) — Разобрать параметры, подготовленные `apr_getopt_init()`: длинные с `--` и односимвольные с `-`.
- [`text\apr_password_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L524) — Вывести приглашение и прочитать пароль из `stdin`.
- [`text\apr_pescape_echo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L541) — Экранировать управляющие символы строки как команда оболочки `echo` и вернуть результат из пула.
- [`text\apr_pescape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L542) — Заменить специальные символы строки сущностями и вернуть результат из пула.
- [`text\apr_pescape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L543) — Преобразовать двоичные данные в шестнадцатеричную запись и вернуть результат из пула.
- [`text\apr_pescape_ldap`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L544) — Экранировать двоичные данные по правилам LDAP и вернуть результат из пула.
- [`text\apr_pescape_path`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L545) — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы и вернуть результат из пула.
- [`text\apr_pescape_path_segment`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L546) — Экранировать сегмент пути по RFC1808 и вернуть результат из пула.
- [`text\apr_pescape_shell`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L547) — Экранировать строку для shell и выделить результат из пула.
- [`text\apr_pescape_urlencoded`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L548) — Закодировать строку для формы HTML в формате URL и выделить результат из пула.
- [`text\apr_punescape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L658) — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- [`text\apr_punescape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L659) — Преобразовать шестнадцатеричную запись в двоичные данные и вернуть результат из пула.
- [`text\apr_punescape_url`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L660) — Декодировать URL, сохранив зарезервированные символы; выделить результат из пула.
- [`text\apr_tokenize_to_argv`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L848) — Преобразовать строку аргументов программы в массив строк с завершающим указателем `NULL`.
- [`text\apr_unescape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L857) — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- [`text\apr_unescape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L858) — Преобразовать шестнадцатеричную строку в двоичные данные.
- [`text\apr_unescape_url`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L859) — Декодировать URL, сохранив зарезервированные символы.

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

- [`text\SDL_asprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6196) — Выполнить форматирование как `asprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_atof`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6205) — Прочитать `double` из строки.
- [`text\SDL_atoi`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6206) — Прочитать `int` из строки.
- [`text\SDL_itoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6288) — Преобразовать целое число в строку.
- [`text\SDL_lltoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6289) — Преобразовать целое `long long` в строку.
- [`text\SDL_ltoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6296) — Преобразовать целое `long` в строку.
- [`text\SDL_snprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6339) — Выполнить форматирование как `snprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_sscanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6343) — Разобрать строку как `sscanf()` без зависимости от стандартного runtime C.
- [`text\SDL_strtod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6368) — Прочитать `double` из строки.
- [`text\SDL_strtok_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6370) — Разделить строку на токены как `strtok_r()` без зависимости от стандартного runtime C.
- [`text\SDL_strtol`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6372) — Прочитать `long` из строки.
- [`text\SDL_strtoll`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6373) — Прочитать `long long` из строки.
- [`text\SDL_strtoul`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6374) — Прочитать `unsigned long` из строки.
- [`text\SDL_strtoull`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6375) — Прочитать `unsigned long long` из строки.
- [`text\SDL_swprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6377) — Выполнить форматирование широких символов как `swprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_uitoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6384) — Преобразовать беззнаковое целое число в строку.
- [`text\SDL_ulltoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6385) — Преобразовать беззнаковое целое `long long` в строку.
- [`text\SDL_ultoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6386) — Преобразовать беззнаковое целое `long` в строку.
- [`text\SDL_vasprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6391) — Выполнить форматирование как `vasprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_vsnprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6392) — Выполнить форматирование как `vsnprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_vsscanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6393) — Разобрать строку как `vsscanf()` без зависимости от стандартного runtime C.
- [`text\SDL_vswprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6394) — Выполнить форматирование широких символов как `vswprintf()` без зависимости от стандартного runtime C.
- [`text\apr_atoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L264) — Прочитать десятичную строку как 64-битное число.
- [`text\apr_cstr_atoi`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L291) — Прочитать 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_atoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L292) — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_strtoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L304) — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_strtoui64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L305) — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_itoa`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L474) — Преобразовать `int` в строку, выделенную из пула.
- [`text\apr_ltoa`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L476) — Преобразовать `long` в строку, выделенную из пула.
- [`text\apr_psprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L652) — Вывести данные с форматированием в стиле `printf`.
- [`text\apr_pvsprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L661) — Вывести данные с форматированием в стиле `printf`.
- [`text\apr_snprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L727) — Выполнить `snprintf` на основе `apr_vformatter`.
- [`text\apr_strtoff`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L767) — Преобразовать строку с числом в значение `apr_off_t`.
- [`text\apr_strtoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L768) — Прочитать числовую строку как 64-битное число.
- [`text\apr_strtok`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L769) — Разделить строку на отдельные токены с завершающим NUL.
- [`text\apr_vformatter`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L862)
- [`text\apr_vsnprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L863) — Выполнить `vsnprintf` на основе `apr_vformatter`.
- [`text\d2exp`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L41)
- [`text\d2exp_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L42)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L43)
- [`text\d2fixed`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L44)
- [`text\d2fixed_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L45)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L46)
- [`text\d2s`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L47)
- [`text\d2s_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L48)
- [`text\d2s_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L49)
- [`text\f2s`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L50)
- [`text\f2s_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L51)
- [`text\f2s_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L52)
- [`text\gb_bprintf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L424)
- [`text\gb_bprintf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L425)
- [`text\gb_fprintf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L492)
- [`text\gb_fprintf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L493)
- [`text\gb_printf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L578)
- [`text\gb_printf_err`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L579)
- [`text\gb_printf_err_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L580)
- [`text\gb_printf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L581)
- [`text\gb_snprintf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L615)
- [`text\gb_snprintf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L616)
- [`text\gb_strtok`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L657)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L113)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L114)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L115)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L116)
- [`text\stbsp_set_separators`](../../docs/core_catalog/catalog/base_stb.lmx#L1499)
- [`text\stbsp_snprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1500)
- [`text\stbsp_sprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1501)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1502)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1503)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/catalog/base_stb.lmx#L1504)

<a id="example-capi_03546f11cfae0158"></a>
### Пример: `text\d2s_buffered_n`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx)

<a id="purpose-encoding"></a>
## Кодировки и Unicode

- [`text\gb_string_append_rune`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L635)
- [`text\utf8casecmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L46)
- [`text\utf8casestr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L47)
- [`text\utf8cat`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L48)
- [`text\utf8catcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L49)
- [`text\utf8chr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L50)
- [`text\utf8cmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L51)
- [`text\utf8codepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L52)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L53)
- [`text\utf8codepointsize`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L54)
- [`text\utf8coll`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L55)
- [`text\utf8cpy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L56)
- [`text\utf8cspn`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L57)
- [`text\utf8dup`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L58)
- [`text\utf8dup_ex`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L59)
- [`text\utf8fry`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L60)
- [`text\utf8islower`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L61)
- [`text\utf8isupper`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L62)
- [`text\utf8len`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L63)
- [`text\utf8lwr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L64)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L65)
- [`text\utf8makevalid`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L66)
- [`text\utf8ncasecmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L67)
- [`text\utf8ncat`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L68)
- [`text\utf8ncmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L69)
- [`text\utf8ncpy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L70)
- [`text\utf8ndup`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L71)
- [`text\utf8ndup_ex`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L72)
- [`text\utf8nlen`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L73)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L74)
- [`text\utf8nvalid`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L75)
- [`text\utf8pbrk`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L76)
- [`text\utf8rchr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L77)
- [`text\utf8rcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L78)
- [`text\utf8size`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L79)
- [`text\utf8size_lazy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L80)
- [`text\utf8spn`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L81)
- [`text\utf8str`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L82)
- [`text\utf8upr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L83)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L84)
- [`text\utf8valid`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L85)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx)

[Все группы операторов](../operators.ru.md)
