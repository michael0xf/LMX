# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10610) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L1535) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L3684) | Память, строки, контейнеры, файлы и системные службы. |
| Ryū | [Справка](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L8953) | Кратчайшая запись числа с плавающей точкой, восстанавливающая исходное значение, а также фиксированный и экспоненциальный форматы. |
| tiny-regex-c | [Справка](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10749) | Сопоставление компактного подмножества регулярных выражений с возвратом позиции и длины совпадения. |
| LibWapcaplet | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L4664) | Интернирование строк байтов в общей таблице со счётчиками ссылок: одинаковые строки используют одну запись. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L12) | Строки в пулах памяти, экранирование, разбиение и форматирование. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9185) | Переносимые строковые функции, форматирование и преобразование UTF-8. |
| utf8.h | [Справка](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L13404) | Операции строк UTF-8 учитывают кодовую точку и число байтов её кодирования как отдельные величины. |

## Связанные группы

- [Шрифты](text-font.ru.md) — `text\font`.
- [Регулярные выражения](text-regex.ru.md) — `text\regex`.
- [Поиск в тексте](text-search.ru.md) — `text\search`.
- [Текст Unicode](text-unicode.ru.md) — `text\unicode`.

## Стандартные методы

### Поиск и преобразование текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text\compare`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L92) | `compare(first, second, order)` | Сравнить байтовые строки лексикографически и вернуть -1, 0 или 1. По умолчанию: `order` — `0`. |
| [`text\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L283) | `format(value, base)` | Записать точное целое в системе счисления с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text\indexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L47) | `indexOf(text, part, start, same)` | Найти первое вхождение байтовой подстроки с указанной позиции; вернуть -1 при отсутствии. По умолчанию: `start` — `0`, `same` — `0`. |
| [`text\lastIndexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L57) | `lastIndexOf(text, part, start, same)` | Найти последнее вхождение байтовой подстроки не позже указанной позиции. По умолчанию: `start` — `length(text)`, `same` — `0`. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L203) | `padLeft(text, width, fill)` | Дополнить текст слева повторением заполнителя до заданной ширины. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L209) | `padRight(text, width, fill)` | Дополнить текст справа повторением заполнителя до заданной ширины. |
| [`text\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L313) | `parse(text, base)` | Разобрать целую строку как точное знаковое целое с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text\removePrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L267) | `removePrefix(text, affix, same)` | Удалить один совпавший буквальный префикс. По умолчанию: `same` — `0`. |
| [`text\removeSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L273) | `removeSuffix(text, affix, same)` | Удалить один совпавший буквальный суффикс. По умолчанию: `same` — `0`. |
| [`text\translate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L219) | `translate(text, from, to, same)` | Одновременно заменить байты по двум равным по длине алфавитам. По умолчанию: `same` — `0`. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L155) | `trim(text, chars, predicate, same)` | Удалить выбранные граничные символы с обоих концов текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L167) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L161) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста. По умолчанию: `predicate` — `0`, `same` — `0`. |

### Профили последовательностей и текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L106) (text) | `cycle(items, count, rejectNegative)` | Повторить текст заданное конечное число раз. По умолчанию: `rejectNegative` — `0`. |
| [`text\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L97) (text) | `join(parts, separator)` | Объединить текстовые части с заданным разделителем. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L86) (text) | `padLeft(text, width, fill)` | Дополнить текст слева до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L89) (text) | `padRight(text, width, fill)` | Дополнить текст справа до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L71) (text) | `trim(text, chars, predicate, same)` | Удалить выбранные символы с обоих концов текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L77) (text) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L74) (text) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |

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

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L14167) — Получить строковое представление `SDL_GUID` в ASCII.
- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L14168) — Получить предпочитаемую пользователем локаль.
- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L14169) — Преобразовать строку GUID в структуру `SDL_GUID`.
- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L10107) — Получить длину строки как `strlen()` без зависимости от стандартного runtime C.
- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L14356) — Перевести строку в нижний регистр.
- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L10112) — Получить ограниченную длину строки как `strnlen()` без зависимости от стандартного runtime C.
- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L14364) — Найти первое вхождение подстроки, проверяя не более `n` байтов.
- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L14365) — Найти первое вхождение любого символа из `breakset` и вернуть указатель на него.
- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L10116) — Развернуть содержимое строки.
- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L14378) — Перевести строку в верхний регистр.
- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L14180) — Прочитать беззнаковое 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L14181) — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L14184)
- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L14187) — Пропустить префикс `prefix` в строке `str` с завершающим NUL и вернуть указатель на следующий символ.
- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L14213)
- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L14280) — Преобразовать `apr_off_t` в строку, выделенную из пула.
- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L14332) — Представить размер `apr_off_t` компактной строкой из четырёх символов: байты, K, M, T и т. д.; единицы растут в 2^10, а не в 10^3 раз.
- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L14318)
- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L14319)
- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L14320)
- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L14321)
- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L14322)
- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L14324)
- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L14341)
- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L14342)
- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L14344)
- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L14345)
- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L14346)
- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L14347)
- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L14348)
- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L14350)
- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L14355)
- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L14363)
- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L14367)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L14251)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L14254)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L14257)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L14258)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L14259)
- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L14271)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L14273)
- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L14276) — Уничтожить `lwc_string`, на которую не осталось ссылок.
- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L14277)

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Пример: `text\lwc_intern_string`

Интернирование трёх ASCII-байтов LMX и проверка сохранённых длины и содержимого.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\libwapcaplet\prepared\lwc_intern_string(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L61) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L92)

<a id="purpose-classification"></a>
## Классы символов и регистр

Предикаты определяют класс символа: цифра, буква, пробел или знак. Байтовые и Unicode-интерфейсы принимают разные единицы; преобразование регистра следует правилам выбранного семейства.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | Проверяемый символ или исходная/целевая строка при изменении регистра; hash/ret получает результат соответствующего строкового запроса. |

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L14221) — Проверить, является ли символ буквой или цифрой.
- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L14222) — Проверить, является ли символ буквой.
- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L14223) — Проверить, является ли символ пробелом или табуляцией.
- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L14224) — Проверить, является ли символ управляющим.
- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L14225) — Проверить, является ли символ цифрой.
- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L14226) — Проверить, является ли символ печатным и отличным от пробела.
- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L14227) — Проверить, относится ли символ к нижнему регистру.
- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L14228) — Проверить, является ли символ печатным.
- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L14229) — Проверить, является ли символ знаком пунктуации.
- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L14230) — Проверить, является ли символ пробельным.
- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L14231) — Проверить, относится ли символ к верхнему регистру.
- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L14232) — Проверить, является ли символ шестнадцатеричной цифрой.
- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L14327) — Найти первое вхождение подстроки в строке UTF-8 без учёта регистра.
- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L14381) — Перевести английские буквы нижнего диапазона ASCII в нижний регистр.
- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L14382) — Перевести английские буквы нижнего диапазона ASCII в верхний регистр.
- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L14176) — Удалить из строки все пробельные символы.
- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L14323)
- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L14325)
- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L14340)
- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L14349)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L14235)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L14236)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L14237)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L14238)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L14239)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L14240)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L14241)
- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L14242)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L14243)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L14244)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L14245)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L14246)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L14247)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L14267)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L14268)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L14269)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L14274) — Получить хеш содержимого строки без учёта регистра.
- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L14278) — Получить вариант `lwc_string` в нижнем регистре.

<a id="purpose-comparison"></a>
## Сравнение и поиск

Сравнение определяет порядок строк, поиск — позицию символа или подстроки. Варианты с ограничением длины читают заданный диапазон; регистронезависимое сравнение выбирают явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Сравниваемые строки, искомый символ или множество разрешённых/запрещённых символов. Flags выбирает режим сопоставления, matchlength получает длину найденного участка. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L14326) — Сравнить две строки UTF-8 с завершающим нулём без учёта регистра.
- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L14328) — Найти первое вхождение указанного байта в строке.
- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L10103) — Сравнить две строки UTF-8 с завершающим нулём.
- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L14359) — Сравнить две строки UTF-8 без учёта регистра в пределах указанного числа байтов.
- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L10110) — Сравнить две строки UTF-8 в пределах указанного числа байтов.
- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L14366) — Найти последнее вхождение указанного байта в строке.
- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L14368) — Найти первое вхождение указанной подстроки.
- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L14182) — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L14183) — Сравнить `atr1` и `atr2` без учёта регистра 26 латинских букв стандартного алфавита C/POSIX.
- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L14185)
- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L14186)
- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L14214) — Сопоставить строку с шаблоном: вернуть `APR_SUCCESS` при совпадении и `APR_FNM_NOMATCH` в противном случае.
- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L14215) — Проверить, является ли заданный шаблон регулярным выражением.
- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L14279) — Найти в каталоге все файлы, соответствующие шаблону.
- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L14357) — Сравнить две строки в естественном порядке без учёта регистра.
- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L14358) — Сравнить две строки в естественном порядке.
- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L14329)
- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L14339)
- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L14360)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L14248)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L14249)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L14250)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L14252)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L14255)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L14260)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L14261)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L14262)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L14275) — Сравнить две интернированные строки без учёта регистра.
- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L14305)
- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L14306)
- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L14307)

<a id="example-capi_25f09bf8f4ed9160"></a>
### Пример: `text\re_match`

Поиск a+ в caaab: смещение 1, длина 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\tiny_regex_c\prepared\re_match(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L57) · [Тест на LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L78)

<a id="purpose-editing"></a>
## Копирование, соединение и изменение

Копирование и соединение требуют достаточной ёмкости назначения. Функции выделения возвращают новый буфер, а ограниченные варианты отдельно сообщают длину или оставшееся место по своему контракту.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Назначение и источники копирования/соединения с длинами. Vec/nvec задаёт набор частей; sep_chars и chop_whitespace управляют разделением и обрезкой. |

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L14331) — Выделить копию строки.
- [`text\strlcat`](../../docs/core_catalog/bindings/text.lm2#L14353)
- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L10106)
- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L14362) — Выделить копию строки длиной не более `n` символов.
- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L14177) — При `dst_size > 0` скопировать из `src` в `dst` не более `dst_size - 1` байтов до первого `NUL` и завершить результат `NUL`; при `dst_size == 0` ничего не записывать.
- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L14189) — Разделить строку как `apr_cstr_split()`, добавив элементы в существующий массив.
- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L14290) — Скопировать блок памяти.
- [`text\pstrcat`](../../docs/core_catalog/bindings/text.lm2#L14296) — Соединить несколько строк, выделив память из пула.
- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L14297) — Соединить строки, заданные вектором в стиле `writev`.
- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L14298) — Скопировать строку в память, выделенную из пула.
- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L14299) — Создать строку с завершающим нулём, скопировав последовательность символов и добавив нулевой байт.
- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L14300) — Скопировать не более `n` символов строки в память из пула и завершить новую строку `NUL`.
- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L14317)
- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L14330)
- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L14333)
- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L14334)
- [`text\string_append_fmt`](../../docs/core_catalog/bindings/text.lm2#L14335)
- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L14336)
- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L14338)
- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L14343)
- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L14351)
- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L14352)
- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L14354)
- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L14361)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L14253)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L14256)
- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L14272)

<a id="purpose-tokenization"></a>
## Разделение и разбор

Разбиение выделяет части строки по разделителям. Экранирование готовит текст для конкретного формата — URI, XML, shell или LDAP; его правила выбирают по месту последующего использования.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `len`, `slen`, `srclen`, `bufsize` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Результат экранирования/разбора, символы и флаги выбранного формата. Sep задаёт разделитель, token_context/cont сохраняет позицию между вызовами разбиения. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L14188) — Разбить вход на подстроки, используя любой символ из `sep` как разделитель.
- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L14192) — Получить следующий токен из `*str`, используя любой символ из `sep` как разделитель.
- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L14202) — Экранировать управляющие символы строки как команда оболочки `echo`.
- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L14203) — Заменить специальные символы строки сущностями.
- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L14204) — Преобразовать двоичные данные в шестнадцатеричную запись.
- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L14205) — Экранировать двоичные данные по правилам LDAP.
- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L14206) — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы.
- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L14207) — Экранировать сегмент пути по RFC1808.
- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L14208) — Экранировать строку для shell.
- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L14209) — Закодировать строку для формы HTML в формате URL.
- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L14218) — Разобрать параметры, подготовленные `apr_getopt_init()`.
- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L14219) — Подготовить аргументы для разбора через `apr_getopt()`.
- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L14220) — Разобрать параметры, подготовленные `apr_getopt_init()`: длинные с `--` и односимвольные с `-`.
- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L14281) — Вывести приглашение и прочитать пароль из `stdin`.
- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L14282) — Экранировать управляющие символы строки как команда оболочки `echo` и вернуть результат из пула.
- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L14283) — Заменить специальные символы строки сущностями и вернуть результат из пула.
- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L14284) — Преобразовать двоичные данные в шестнадцатеричную запись и вернуть результат из пула.
- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L14285) — Экранировать двоичные данные по правилам LDAP и вернуть результат из пула.
- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L14286) — Преобразовать путь ОС в URL по правилам RFC1808 с учётом платформы и вернуть результат из пула.
- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L14287) — Экранировать сегмент пути по RFC1808 и вернуть результат из пула.
- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L14288) — Экранировать строку для shell и выделить результат из пула.
- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L14289) — Закодировать строку для формы HTML в формате URL и выделить результат из пула.
- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L14301) — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L14302) — Преобразовать шестнадцатеричную запись в двоичные данные и вернуть результат из пула.
- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L14303) — Декодировать URL, сохранив зарезервированные символы; выделить результат из пула.
- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L14380) — Преобразовать строку аргументов программы в массив строк с завершающим указателем `NULL`.
- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L14386) — Декодировать HTML-сущности и числовые ссылки на символы в строке.
- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L14387) — Преобразовать шестнадцатеричную строку в двоичные данные.
- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L14388) — Декодировать URL, сохранив зарезервированные символы.

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

Число можно записать в строку или разобрать из неё с выбранным основанием и форматом. Ryū поддерживает кратчайшую запись, восстанавливающую исходное floating-point значение, и варианты с заданной точностью. Длина результата и завершающий NUL задаются интерфейсом.

### Разбор чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `text`, `src` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Основание числа, место конца разбора и допустимые границы. Delim/saveptr/state обслуживают отдельные операции последовательного разбиения текста. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L14171) — Прочитать `double` из строки.
- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L14172) — Прочитать `int` из строки.
- [`text\sscanf`](../../docs/core_catalog/bindings/text.lm2#L14310) — Разобрать строку как `sscanf()` без зависимости от стандартного runtime C.
- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L14369) — Прочитать `double` из строки.
- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L14373) — Разделить строку на токены как `strtok_r()` без зависимости от стандартного runtime C.
- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L14374) — Прочитать `long` из строки.
- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L14375) — Прочитать `long long` из строки.
- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L14376) — Прочитать `unsigned long` из строки.
- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L14377) — Прочитать `unsigned long long` из строки.
- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L14432) — Разобрать строку как `vsscanf()` без зависимости от стандартного runtime C.
- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L14173) — Прочитать десятичную строку как 64-битное число.
- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L14178) — Прочитать 32-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L14179) — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L14190) — Прочитать 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L14191) — Прочитать беззнаковое 64-битное число из строки `str` с завершающим NUL и записать его в `*n`.
- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L14370) — Преобразовать строку с числом в значение `apr_off_t`.
- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L14371) — Прочитать числовую строку как 64-битное число.
- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L14372) — Разделить строку на отдельные токены с завершающим NUL.
- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L4663)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L14263)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L14264)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L14265)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L14266)

### Кратчайшие и точные десятичные формы

| Аргументы | Назначение и использование |
| --- | --- |
| `result`, `d`, `f`, `precision` | Преобразуемое floating-point число и буфер результата Ryū. Precision задаёт число десятичных разрядов у fixed/exp-вариантов; кратчайшие варианты выбирают запись автоматически. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L14193)
- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L14194)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14195)
- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L14196)
- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L14197)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14198)
- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L14199)
- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L14200)
- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14201)
- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L14210)
- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L14211)
- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14212)

<a id="example-capi_03546f11cfae0158"></a>
#### Пример: `text\d2s_buffered_n`

Запись double со значением 1 в кратчайшем экспоненциальном формате с точным обратным преобразованием.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\ryu\prepared\d2s_buffered_n(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `f` | `1.0` — Точно представимое значение `double`. |
| `result` | Доступный для записи нативный буфер `char` ёмкостью не менее 25 байтов. |

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L75)

### Форматирование в буфер или новую строку

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `text` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | Шаблон и значения форматирования либо число с основанием radix. Buf получает текст, strp — выделенную строку; callback/flush_func получает порции вывода и пользовательское состояние. |

- [`text\asprintf`](../../docs/core_catalog/bindings/text.lm2#L14170) — Выполнить форматирование как `asprintf()` без зависимости от стандартного runtime C.
- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L10095) — Преобразовать целое число в строку.
- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L14234) — Преобразовать целое `long long` в строку.
- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L10097) — Преобразовать целое `long` в строку.
- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/text.lm2#L10098) — Выполнить форматирование как `snprintf()` без зависимости от стандартного runtime C.
- [`text\swprintf`](../../docs/core_catalog/bindings/text.lm2#L14379) — Выполнить форматирование широких символов как `swprintf()` без зависимости от стандартного runtime C.
- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L14383) — Преобразовать беззнаковое целое число в строку.
- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L14384) — Преобразовать беззнаковое целое `long long` в строку.
- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L14385) — Преобразовать беззнаковое целое `long` в строку.
- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L14429) — Выполнить форматирование как `vasprintf()` без зависимости от стандартного runtime C.
- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L10132) — Выполнить форматирование как `vsnprintf()` без зависимости от стандартного runtime C.
- [`text\vswprintf`](../../docs/core_catalog/bindings/text.lm2#L14433) — Выполнить форматирование широких символов как `vswprintf()` без зависимости от стандартного runtime C.
- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L14233) — Преобразовать `int` в строку, выделенную из пула.
- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L14270) — Преобразовать `long` в строку, выделенную из пула.
- [`text\psprintf`](../../docs/core_catalog/bindings/text.lm2#L14295) — Вывести данные с форматированием в стиле `printf`.
- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L14304) — Вывести данные с форматированием в стиле `printf`.
- [`text\snprintf`](../../docs/core_catalog/bindings/text.lm2#L14308) — Выполнить `snprintf` на основе `apr_vformatter`.
- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L14430)
- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L14431) — Выполнить `vsnprintf` на основе `apr_vformatter`.
- [`text\bprintf`](../../docs/core_catalog/bindings/text.lm2#L14174)
- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L14175)
- [`text\fprintf`](../../docs/core_catalog/bindings/text.lm2#L14216)
- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L14217)
- [`text\printf`](../../docs/core_catalog/bindings/text.lm2#L14291)
- [`text\printf_err`](../../docs/core_catalog/bindings/text.lm2#L14292)
- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L14293)
- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L14294)
- [`text\gb\snprintf`](../../docs/core_catalog/bindings/text.lm2#L4624)
- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L14309)
- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L14311)
- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/text.lm2#L14312)
- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/text.lm2#L14313)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L14314)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L14315)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L14316)

<a id="purpose-encoding"></a>
## Кодировки и Unicode

UTF-8 представляет кодовую точку одним или несколькими байтами. Функции обхода, длины и копирования различают эти единицы; перед изменением строки проверяют доступную ёмкость в байтах.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8, кодовая точка или строка назначения. Out_codepoint принимает декодированный символ, replacement задаёт символ/строку замены. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L14337)
- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L14389)
- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L14390)
- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L14391)
- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14392)
- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L14393)
- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L14394)
- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L14395)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L14396)
- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L14397)
- [`text\utf8coll`](../../docs/core_catalog/bindings/text.lm2#L14398)
- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L14399)
- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L14400)
- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L14401)
- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L14402)
- [`text\utf8fry`](../../docs/core_catalog/bindings/text.lm2#L14403)
- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L14404)
- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L14405)
- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L14406)
- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L14407)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14408)
- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L14409)
- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L14410)
- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L14411)
- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L14412)
- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L14413)
- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L14414)
- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L14415)
- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L14416)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L14417)
- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L14418)
- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L14419)
- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L14420)
- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14421)
- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L14422)
- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L14423)
- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L14424)
- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L14425)
- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L14426)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14427)
- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L14428)

<a id="example-capi_53f1a42c1a9d876a"></a>
### Пример: `text\utf8codepointsize`

Расчёт трёхбайтовой ширины UTF-8 для U+20AC, знака евро.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\utf8\prepared\utf8codepointsize(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_chr` | `8364` — Корректное скалярное значение Unicode `U+20AC`. |

Условия примера:

- Передайте корректное скалярное значение. Функция ширины сама по себе не проверяет отрицательные значения, суррогаты и значения выше максимума Unicode.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L63)

[Все группы операторов](../operators.ru.md)
