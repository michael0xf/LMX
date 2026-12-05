# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `needle`, `prefix`, `haystack`, `suffix` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `slen`, `capacity`, `num_bytes`, `size` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `a`, `p`, `guid`, `pszGUID`, `cbGUID`, `pchGUID`, `size`, `capacity` | Аллокатор/пул, место строкового результата или GUID с буфером заданной ёмкости. Callback получает пользовательское pw при обходе интернированных строк. |

- [`text\SDL_GUIDToString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46186) — Получить строковое представление `SDL_GUID` в ASCII.
- [`text\SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49033) — Получить предпочитаемую пользователем локаль.
- [`text\SDL_StringToGUID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56125) — Преобразовать строку GUID в структуру `SDL_GUID`.
- [`text\SDL_strlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58262) — Получить длину строки как `strlen()` без зависимости от стандартного runtime C.
- [`text\SDL_strlwr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58274) — Перевести строку в нижний регистр.
- [`text\SDL_strnlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58327) — Получить ограниченную длину строки как `strnlen()` без зависимости от стандартного runtime C.
- [`text\SDL_strnstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58340) — Найти первое вхождение подстроки, проверяя не более `n` байтов.
- [`text\SDL_strpbrk`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58354) — Найти первое вхождение любого символа из `breakset` и вернуть указатель на него.
- [`text\SDL_strrev`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58380) — Развернуть содержимое строки.
- [`text\SDL_strupr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58488) — Перевести строку в верхний регистр.
- [`text\apr_cstr_atoui`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5608) — Прочитать беззнаковое 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_atoui64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5621) — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_count_newlines`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5661)
- [`text\apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5699) — Пропустить префикс `prefix` в строке `str` с завершающим NUL и вернуть указатель на следующий символ.
- [`text\apr_filepath_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7102)
- [`text\apr_off_t_toa`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7887) — Преобразовать `apr_off_t` в строку, выделенную из пула.
- [`text\apr_strfsize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11350) — Представить размер `apr_off_t` компактной строкой из четырёх символов: байты, K, M, T и т. д.; единицы растут в 2^10, а не в 10^3 раз.
- [`text\gb_str_has_prefix`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5489)
- [`text\gb_str_has_suffix`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5502)
- [`text\gb_str_to_f32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5515)
- [`text\gb_str_to_f64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5528)
- [`text\gb_str_to_i64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5541)
- [`text\gb_str_to_u64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5567)
- [`text\gb_string_capacity`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5723)
- [`text\gb_string_clear`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5735)
- [`text\gb_string_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5760)
- [`text\gb_string_length`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5772)
- [`text\gb_string_make`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5784)
- [`text\gb_string_make_length`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5797)
- [`text\gb_string_make_reserve`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5811)
- [`text\gb_string_set`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5837)
- [`text\gb_strlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5889)
- [`text\gb_strnlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5929)
- [`text\gb_strrev`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5942)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1204)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1242)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1281)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1294)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1308)
- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L81)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L110)
- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L150) — Уничтожить `lwc_string`, на которую не осталось ссылок.
- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L162)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | Проверяемый символ или исходная/целевая строка при изменении регистра; hash/ret получает результат соответствующего строкового запроса. |

- [`text\SDL_isalnum`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42096) — Проверить, является ли символ буквой или цифрой.
- [`text\SDL_isalpha`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42104) — Проверить, является ли символ буквой.
- [`text\SDL_isblank`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42112) — Проверить, является ли символ пробелом или табуляцией.
- [`text\SDL_iscntrl`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42120) — Проверить, является ли символ управляющим.
- [`text\SDL_isdigit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42128) — Проверить, является ли символ цифрой.
- [`text\SDL_isgraph`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42136) — Проверить, является ли символ печатным и отличным от пробела.
- [`text\SDL_islower`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42160) — Проверить, относится ли символ к нижнему регистру.
- [`text\SDL_isprint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42184) — Проверить, является ли символ печатным.
- [`text\SDL_ispunct`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42192) — Проверить, является ли символ знаком пунктуации.
- [`text\SDL_isspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42200) — Проверить, является ли символ пробельным.
- [`text\SDL_isupper`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42208) — Проверить, относится ли символ к верхнему регистру.
- [`text\SDL_isxdigit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42216) — Проверить, является ли символ шестнадцатеричной цифрой.
- [`text\SDL_strcasestr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58183) — Найти первое вхождение подстроки в строке UTF-8 без учёта регистра.
- [`text\SDL_tolower`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42362) — Перевести английские буквы нижнего диапазона ASCII в нижний регистр.
- [`text\SDL_toupper`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42370) — Перевести английские буквы нижнего диапазона ASCII в верхний регистр.
- [`text\apr_collapse_spaces`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5543) — Удалить из строки все пробельные символы.
- [`text\gb_str_to_lower`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5555)
- [`text\gb_str_to_upper`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5581)
- [`text\gb_string_available_space`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5711)
- [`text\gb_string_make_space_for`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5824)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L564)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L572)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L580)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L588)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L596)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L604)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L612)
- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L620)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L628)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L636)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L644)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L652)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L660)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L681)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L689)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L697)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L123) — Получить хеш содержимого строки без учёта регистра.
- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L174) — Получить вариант `lwc_string` в нижнем регистре.

<a id="purpose-comparison"></a>
## Сравнение и поиск

Сравнение определяет порядок строк, поиск — позицию символа или подстроки. Варианты с ограничением длины читают заданный диапазон; регистронезависимое сравнение выбирают явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Сравниваемые строки, искомый символ или множество разрешённых/запрещённых символов. Flags выбирает режим сопоставления, matchlength получает длину найденного участка. |

- [`text\SDL_strcasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58170) — Сравнить две строки UTF-8 с завершающим нулём без учёта регистра.
- [`text\SDL_strchr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58196) — Найти первое вхождение указанного байта в строке.
- [`text\SDL_strcmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58209) — Сравнить две строки UTF-8 с завершающим нулём.
- [`text\SDL_strncasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58286) — Сравнить две строки UTF-8 без учёта регистра в пределах указанного числа байтов.
- [`text\SDL_strncmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58300) — Сравнить две строки UTF-8 в пределах указанного числа байтов.
- [`text\SDL_strrchr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58367) — Найти последнее вхождение указанного байта в строке.
- [`text\SDL_strstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58392) — Найти первое вхождение указанной подстроки.
- [`text\apr_cstr_casecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5634) — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- [`text\apr_cstr_casecmpn`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5647) — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- [`text\apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5673)
- [`text\apr_cstr_match_list`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5686)
- [`text\apr_fnmatch`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7142) — Сопоставить строку с шаблоном: вернуть `APR_SUCCESS` при совпадении и `APR_FNM_NOMATCH` в противном случае.
- [`text\apr_fnmatch_test`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7156) — Проверить, является ли заданный шаблон регулярным выражением.
- [`text\apr_match_glob`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7747) — Найти в каталоге все файлы, соответствующие шаблону.
- [`text\apr_strnatcasecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11379) — Сравнить две строки в естественном порядке без учёта регистра.
- [`text\apr_strnatcmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11392) — Сравнить две строки в естественном порядке.
- [`text\gb_strcmp`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5593)
- [`text\gb_string_are_equal`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5698)
- [`text\gb_strncmp`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5901)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1165)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1178)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1191)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1217)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1254)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1321)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1334)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1347)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L136) — Сравнить две интернированные строки без учёта регистра.
- [`text\re_compile`](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3#L36)
- [`text\re_match`](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3#L48)
- [`text\re_matchp`](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3#L62)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Назначение и источники копирования/соединения с длинами. Vec/nvec задаёт набор частей; sep_chars и chop_whitespace управляют разделением и обрезкой. |

- [`text\SDL_strdup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58222) — Выделить копию строки.
- [`text\SDL_strlcat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58234)
- [`text\SDL_strlcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58248)
- [`text\SDL_strndup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58314) — Выделить копию строки длиной не более `n` символов.
- [`text\apr_cpystrn`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5556) — При `dst_size > 0` скопировать из `src` в `dst` не более `dst_size - 1` байтов до первого `NUL` и завершить результат `NUL`; при `dst_size == 0` ничего не записывать.
- [`text\apr_cstr_split_append`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5727) — Разделить строку как `apr_cstr_split()`, добавив элементы в существующий массив.
- [`text\apr_pmemdup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8704) — Скопировать блок памяти.
- [`text\apr_pstrcat`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9945) — Соединить несколько строк, выделив память из пула.
- [`text\apr_pstrcatv`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9958) — Соединить строки, заданные вектором в стиле `writev`.
- [`text\apr_pstrdup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9973) — Скопировать строку в память, выделенную из пула.
- [`text\apr_pstrmemdup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9986) — Создать строку с завершающим нулём, скопировав последовательность символов и добавив нулевой байт.
- [`text\apr_pstrndup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10000) — Скопировать не более `n` символов строки в память из пула и завершить новую строку `NUL`.
- [`text\gb_str_concat`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5472)
- [`text\gb_strcpy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5606)
- [`text\gb_string_allocation_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5619)
- [`text\gb_string_append`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5631)
- [`text\gb_string_append_fmt`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5644)
- [`text\gb_string_append_length`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5658)
- [`text\gb_string_appendc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5685)
- [`text\gb_string_duplicate`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5747)
- [`text\gb_string_trim`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5850)
- [`text\gb_string_trim_space`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5863)
- [`text\gb_strlcpy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5875)
- [`text\gb_strncpy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5915)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1230)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1268)
- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L95)

<a id="purpose-tokenization"></a>
## Разделение и разбор

Разбиение выделяет части строки по разделителям. Экранирование готовит текст для конкретного формата — URI, XML, shell или LDAP; его правила выбирают по месту последующего использования.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `len`, `slen`, `srclen`, `bufsize` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Результат экранирования/разбора, символы и флаги выбранного формата. Sep задаёт разделитель, token_context/cont сохраняет позицию между вызовами разбиения. |

- [`text\apr_cstr_split`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5712) — Разбить вход на подстроки, используя любой символ из `sep` как разделитель.
- [`text\apr_cstr_tokenize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5775) — Получить следующий токен из `*str`, используя любой символ из `sep` как разделитель.
- [`text\apr_escape_echo`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6181) — Экранировать управляющие символы строки как команда оболочки `echo`.
- [`text\apr_escape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6197) — Заменить специальные символы строки сущностями.
- [`text\apr_escape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6213) — Преобразовать двоичные данные в шестнадцатеричную запись.
- [`text\apr_escape_ldap`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6229) — Экранировать двоичные данные по правилам LDAP.
- [`text\apr_escape_path`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6245) — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы.
- [`text\apr_escape_path_segment`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6261) — Экранировать сегмент пути по RFC1808.
- [`text\apr_escape_shell`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6276) — Экранировать строку для shell.
- [`text\apr_escape_urlencoded`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6291) — Закодировать строку для формы HTML в формате URL.
- [`text\apr_getopt`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7209) — Разобрать параметры, подготовленные `apr_getopt_init()`.
- [`text\apr_getopt_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7224) — Подготовить аргументы для разбора через `apr_getopt()`.
- [`text\apr_getopt_long`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7239) — Разобрать параметры, подготовленные `apr_getopt_init()`: длинные с `--` и односимвольные с `-`.
- [`text\apr_password_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8360) — Вывести приглашение и прочитать пароль из `stdin`.
- [`text\apr_pescape_echo`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8593) — Экранировать управляющие символы строки как команда оболочки `echo` и вернуть результат из пула.
- [`text\apr_pescape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8607) — Заменить специальные символы строки сущностями и вернуть результат из пула.
- [`text\apr_pescape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8621) — Преобразовать двоичные данные в шестнадцатеричную запись и вернуть результат из пула.
- [`text\apr_pescape_ldap`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8636) — Экранировать двоичные данные по правилам LDAP и вернуть результат из пула.
- [`text\apr_pescape_path`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8651) — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы и вернуть результат из пула.
- [`text\apr_pescape_path_segment`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8665) — Экранировать сегмент пути по RFC1808 и вернуть результат из пула.
- [`text\apr_pescape_shell`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8678) — Экранировать строку для shell и выделить результат из пула.
- [`text\apr_pescape_urlencoded`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8691) — Закодировать строку для формы HTML в формате URL и выделить результат из пула.
- [`text\apr_punescape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10014) — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- [`text\apr_punescape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10027) — Преобразовать шестнадцатеричную запись в двоичные данные и вернуть результат из пула.
- [`text\apr_punescape_url`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10042) — Декодировать URL, сохранив зарезервированные символы; выделить результат из пула.
- [`text\apr_tokenize_to_argv`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12344) — Преобразовать строку аргументов программы в массив строк с завершающим указателем `NULL`.
- [`text\apr_unescape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12428) — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- [`text\apr_unescape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12443) — Преобразовать шестнадцатеричную строку в двоичные данные.
- [`text\apr_unescape_url`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12459) — Декодировать URL, сохранив зарезервированные символы.

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

Число можно записать в строку или разобрать из неё с выбранным основанием и форматом. Ryū поддерживает кратчайшую запись, восстанавливающую исходное floating-point значение, и варианты с заданной точностью. Длина результата и завершающий NUL задаются интерфейсом.

### Разбор чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `text`, `src` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Основание числа, место конца разбора и допустимые границы. Delim/saveptr/state обслуживают отдельные операции последовательного разбиения текста. |

- [`text\SDL_atof`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57285) — Прочитать `double` из строки.
- [`text\SDL_atoi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57297) — Прочитать `int` из строки.
- [`text\SDL_sscanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58156) — Разобрать строку как `sscanf()` без зависимости от стандартного runtime C.
- [`text\SDL_strtod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58405) — Прочитать `double` из строки.
- [`text\SDL_strtok_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58418) — Разделить строку на токены как `strtok_r()` без зависимости от стандартного runtime C.
- [`text\SDL_strtol`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58432) — Прочитать `long` из строки.
- [`text\SDL_strtoll`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58446) — Прочитать `long long` из строки.
- [`text\SDL_strtoul`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58460) — Прочитать `unsigned long` из строки.
- [`text\SDL_strtoull`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58474) — Прочитать `unsigned long long` из строки.
- [`text\SDL_vsscanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58637) — Разобрать строку как `vsscanf()` без зависимости от стандартного runtime C.
- [`text\apr_atoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5288) — Прочитать десятичную строку как 64-битное число.
- [`text\apr_cstr_atoi`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5582) — Прочитать 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_atoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5595) — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_strtoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5743) — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_cstr_strtoui64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5759) — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\apr_strtoff`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11405) — Преобразовать строку с числом в значение `apr_off_t`.
- [`text\apr_strtoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11420) — Прочитать числовую строку как 64-битное число.
- [`text\apr_strtok`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11434) — Разделить строку на отдельные токены с завершающим NUL.
- [`text\gb_strtok`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5954)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1360)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1373)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1387)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1401)

### Кратчайшие и точные десятичные формы

| Аргументы | Назначение и использование |
| --- | --- |
| `result`, `d`, `f`, `precision` | Преобразуемое floating-point число и буфер результата Ryū. Precision задаёт число десятичных разрядов у fixed/exp-вариантов; кратчайшие варианты выбирают запись автоматически. |

- [`text\d2exp`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L117)
- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L130)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L144)
- [`text\d2fixed`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L158)
- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L171)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L185)
- [`text\d2s`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L199)
- [`text\d2s_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L211)
- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L224)
- [`text\f2s`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L237)
- [`text\f2s_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L249)
- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L262)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `text` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | Шаблон и значения форматирования либо число с основанием radix. Buf получает текст, strp — выделенную строку; callback/flush_func получает порции вывода и пользовательское состояние. |

- [`text\SDL_asprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57271) — Выполнить форматирование как `asprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_itoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57754) — Преобразовать целое число в строку.
- [`text\SDL_lltoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57768) — Преобразовать целое `long long` в строку.
- [`text\SDL_ltoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57806) — Преобразовать целое `long` в строку.
- [`text\SDL_snprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58129) — Выполнить форматирование как `snprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_swprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58500) — Выполнить форматирование широких символов как `swprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_uitoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58515) — Преобразовать беззнаковое целое число в строку.
- [`text\SDL_ulltoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58529) — Преобразовать беззнаковое целое `long long` в строку.
- [`text\SDL_ultoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58543) — Преобразовать беззнаковое целое `long` в строку.
- [`text\SDL_vasprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58608) — Выполнить форматирование как `vasprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_vsnprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58622) — Выполнить форматирование как `vsnprintf()` без зависимости от стандартного runtime C.
- [`text\SDL_vswprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58651) — Выполнить форматирование широких символов как `vswprintf()` без зависимости от стандартного runtime C.
- [`text\apr_itoa`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7721) — Преобразовать `int` в строку, выделенную из пула.
- [`text\apr_ltoa`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7734) — Преобразовать `long` в строку, выделенную из пула.
- [`text\apr_psprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9931) — Вывести данные с форматированием в стиле `printf`.
- [`text\apr_pvsprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10058) — Вывести данные с форматированием в стиле `printf`.
- [`text\apr_snprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10846) — Выполнить `snprintf` на основе `apr_vformatter`.
- [`text\apr_vformatter`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12500)
- [`text\apr_vsnprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12515) — Выполнить `vsnprintf` на основе `apr_vformatter`.
- [`text\gb_bprintf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3380)
- [`text\gb_bprintf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3393)
- [`text\gb_fprintf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4076)
- [`text\gb_fprintf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4090)
- [`text\gb_printf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4993)
- [`text\gb_printf_err`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5006)
- [`text\gb_printf_err_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5019)
- [`text\gb_printf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5032)
- [`text\gb_snprintf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5427)
- [`text\gb_snprintf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5442)
- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/base_stb.lm3#L2458)
- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4841)
- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4856)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4870)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4885)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/base_stb.lm3#L4899)

<a id="purpose-encoding"></a>
## Кодировки и Unicode

UTF-8 представляет кодовую точку одним или несколькими байтами. Функции обхода, длины и копирования различают эти единицы; перед изменением строки проверяют доступную ёмкость в байтах.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8, кодовая точка или строка назначения. Out_codepoint принимает декодированный символ, replacement задаёт символ/строку замены. |

- [`text\gb_string_append_rune`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5672)
- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L369)
- [`text\utf8casestr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L382)
- [`text\utf8cat`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L395)
- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L408)
- [`text\utf8chr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L422)
- [`text\utf8cmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L435)
- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L448)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L461)
- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L473)
- [`text\utf8coll`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L485)
- [`text\utf8cpy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L498)
- [`text\utf8cspn`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L511)
- [`text\utf8dup`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L524)
- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L536)
- [`text\utf8fry`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L550)
- [`text\utf8islower`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L562)
- [`text\utf8isupper`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L574)
- [`text\utf8len`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L586)
- [`text\utf8lwr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L598)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L610)
- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L622)
- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L635)
- [`text\utf8ncat`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L649)
- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L663)
- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L677)
- [`text\utf8ndup`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L691)
- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L704)
- [`text\utf8nlen`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L719)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L732)
- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L745)
- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L758)
- [`text\utf8rchr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L771)
- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L784)
- [`text\utf8size`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L797)
- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L809)
- [`text\utf8spn`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L821)
- [`text\utf8str`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L834)
- [`text\utf8upr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L847)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L859)
- [`text\utf8valid`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L871)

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
