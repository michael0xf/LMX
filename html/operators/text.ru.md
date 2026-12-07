# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L8236) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L1219) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L2955) | Память, строки, контейнеры, файлы и системные службы. |
| Ryū | [Справка](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L7035) | Кратчайшая запись числа с плавающей точкой, восстанавливающая исходное значение, а также фиксированный и экспоненциальный форматы. |
| tiny-regex-c | [Справка](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L8304) | Сопоставление компактного подмножества регулярных выражений с возвратом позиции и длины совпадения. |
| LibWapcaplet | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L3502) | Интернирование строк байтов в общей таблице со счётчиками ссылок: одинаковые строки используют одну запись. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L17) | Строки в пулах памяти, экранирование, разбиение и форматирование. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L7179) | Переносимые строковые функции, форматирование и преобразование UTF-8. |
| utf8.h | [Справка](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10179) | Операции строк UTF-8 учитывают кодовую точку и число байтов её кодирования как отдельные величины. |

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

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L7411)

  Получите строковое представление ASCII для данного SDL_GUID.

  **Форма вызова [`SDL_GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L7411):**

  ```lm2
  text\sdl\GUIDToString(input_guid input_pszGUID input_cbGUID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_guid.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L23) · [SDL_guid.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64fb8c7491bb3890).

- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L7770)

  Сообщите предпочтительный языковой стандарт пользователя.

  **Результат:** завершенный array pointer локали NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L7770):**

  ```lm2
  text\sdl\GetPreferredLocales(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_locale.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L66) · [SDL_locale.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ce9f47b67ae0fb2).

- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L7210)

  Преобразуйте string GUID в structure SDL_GUID.

  **Результат:** structure SDL_GUID.

  **Форма вызова [`SDL_StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L7210):**

  ```lm2
  text\sdl\StringToGUID(input_pchGUID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_guid.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L68) · [SDL_guid.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9f475d96619e219).

- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L7294)

  Это работает точно так же, как strlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в byte, исключая нулевой терминатор) `src`.

  **Форма вызова [`SDL_strlen`](../../docs/core_catalog/bindings/text.lm2#L7294):**

  ```lm2
  text\sdl\strlen(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3019) · [SDL_stdinc.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3037)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e6e3e983070e685).

- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L7743)

  Преобразовать string в нижний регистр.

  **Результат:** в эту function передан pointer `str`.

  **Форма вызова [`SDL_strlwr`](../../docs/core_catalog/bindings/text.lm2#L7743):**

  ```lm2
  text\sdl\strlwr(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3233) · [SDL_stdinc.h:3252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ef971e09b8ea2b8).

- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L7618)

  Это работает точно так же, как strnlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в byte, исключая нулевой терминатор) `src`, но не более `maxlen`.

  **Форма вызова [`SDL_strnlen`](../../docs/core_catalog/bindings/text.lm2#L7618):**

  ```lm2
  text\sdl\strnlen(input_str input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3039) · [SDL_stdinc.h:3061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ba9a6cc0aff561f).

- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L7459)

  Найдите в string длиной до n byte первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strnstr`](../../docs/core_catalog/bindings/text.lm2#L7459):**

  ```lm2
  text\sdl\strnstr(input_haystack input_needle input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3313) · [SDL_stdinc.h:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87cd76834fe8600b).

- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L7250)

  Ищет в string первое вхождение любого символа, содержащегося в наборе разрывов, и возвращает pointer из string на этот символ.

  **Результат:** pointer на местоположение в строке первого появления символа, присутствующего в наборе разрывов, или NULL, если он не найден.

  **Форма вызова [`SDL_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L7250):**

  ```lm2
  text\sdl\strpbrk(input_str input_breakset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3954) · [SDL_stdinc.h:3970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8af9146a5dc659b5).

- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L7750)

  Перевернуть содержимое string.

  **Результат:** `str`.

  **Форма вызова [`SDL_strrev`](../../docs/core_catalog/bindings/text.lm2#L7750):**

  ```lm2
  text\sdl\strrev(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3191) · [SDL_stdinc.h:3210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02806256cc84c5fc).

- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L7757)

  Преобразовать string в верхний регистр.

  **Результат:** в эту function передан pointer `str`.

  **Форма вызова [`SDL_strupr`](../../docs/core_catalog/bindings/text.lm2#L7757):**

  ```lm2
  text\sdl\strupr(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3212) · [SDL_stdinc.h:3231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbb5fa5fe0f3a90b).

- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L316)

  Разберите string C `str` на unsigned битовое число 32 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L316):**

  ```lm2
  text\apr\cstr_atoui(input_n input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L264) · [apr_cstr.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_11cb29a87809e0b1).

- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L806)

  Разберите string C `str` на unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L806):**

  ```lm2
  text\apr\cstr_atoui64(input_n input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L252) · [apr_cstr.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ccf274db4b6e1781).

- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L62)

  Возвращает количество разрывов строк в `msg`, допуская любой вид завершения новой строки (CR, LF, CRLF,  или LFCR), даже несовместимый.

  **Форма вызова [`apr_cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L62):**

  ```lm2
  text\apr\cstr_count_newlines(input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L127) · [apr_cstr.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce193ffa5ddc0802).

- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L111)

  Пропустите общий префикс `prefix` из string C `str` и верните pointer на следующий символ после префикса. Верните `NULL`, если `str` не начинается с `prefix.`.

  **Форма вызова [`apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L111):**

  ```lm2
  text\apr\cstr_skip_prefix(input_str input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L276) · [apr_cstr.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_75435625dd422052).

- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L73)

  вернуть последний элемент пути

  **Результат:** последний элемент пути

  **Форма вызова [`apr_filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L73):**

  ```lm2
  text\apr\filepath_name_get(input_pathname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_lib.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L71) · [apr_lib.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f37ebe768a936a24).

- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L474)

  создать строковое представление apr_off_t, выделенное из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L474):**

  ```lm2
  text\apr\off_t_toa(input_p input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L311) · [apr_strings.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2ef87a3e55c4c66f).

- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L127)

  Отформатируйте двоичный размер (величины 2^10, а не 10^3) из apr_off_t, как byte, K, M, T и т. д., в четырехсимвольную сжатую удобочитаемую string. Обо всех отрицательных размерах сообщается '-', apr_strfsize форматирует только положительные значения.

  **Результат:** Буф передан в apr_strfsize().

  **Форма вызова [`apr_strfsize`](../../docs/core_catalog/bindings/text.lm2#L127):**

  ```lm2
  text\apr\strfsize(input_size input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L364) · [apr_strings.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_179fb7f14ebef23d).

- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L2999)

  **Форма вызова [`gb_str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L2999):**

  ```lm2
  text\gb\str_has_prefix(input_str input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_57ec3afb230fcc1a).

- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3010)

  **Форма вызова [`gb_str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3010):**

  ```lm2
  text\gb\str_has_suffix(input_str input_suffix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8dba916a44c03beb).

- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3256)

  **Форма вызова [`gb_str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3256):**

  ```lm2
  text\gb\str_to_f32(input_str input_end_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e0a79d9ca70bd0e9).

- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3267)

  **Форма вызова [`gb_str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3267):**

  ```lm2
  text\gb\str_to_f64(input_str input_end_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_18c392bb3b23d5f9).

- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3281)

  **Форма вызова [`gb_str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3281):**

  ```lm2
  text\gb\str_to_i64(input_str input_end_ptr input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_09c2eeffd17a9b50).

- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3295)

  Сделать лучше

  **Форма вызова [`gb_str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3295):**

  ```lm2
  text\gb\str_to_u64(input_str input_end_ptr input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_33bbfba2dc5ca20f).

- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3050)

  **Форма вызова [`gb_string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3050):**

  ```lm2
  text\gb\string_capacity(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b8862383050ce3d6).

- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L2971)

  **Форма вызова [`gb_string_clear`](../../docs/core_catalog/bindings/text.lm2#L2971):**

  ```lm2
  text\gb\string_clear(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e81e03c7f682a3b1).

- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L2976)

  **Форма вызова [`gb_string_free`](../../docs/core_catalog/bindings/text.lm2#L2976):**

  ```lm2
  text\gb\string_free(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c8e3e369da87deb5).

- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L3055)

  **Форма вызова [`gb_string_length`](../../docs/core_catalog/bindings/text.lm2#L3055):**

  ```lm2
  text\gb\string_length(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cf1b3d794194c742).

- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L3079)

  **Форма вызова [`gb_string_make`](../../docs/core_catalog/bindings/text.lm2#L3079):**

  ```lm2
  text\gb\string_make(input_a input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_49cac947d39ce7ab).

- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3105)

  **Форма вызова [`gb_string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3105):**

  ```lm2
  text\gb\string_make_length(input_a input_str input_num_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d98125c1d20d1e5a).

- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3067)

  **Форма вызова [`gb_string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3067):**

  ```lm2
  text\gb\string_make_reserve(input_a input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a43dbb961e55faa3).

- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L3141)

  **Форма вызова [`gb_string_set`](../../docs/core_catalog/bindings/text.lm2#L3141):**

  ```lm2
  text\gb\string_set(input_str input_cstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d7619a4dec9efe60).

- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L3019)

  **Форма вызова [`gb_strlen`](../../docs/core_catalog/bindings/text.lm2#L3019):**

  ```lm2
  text\gb\strlen(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a6600473b2590246).

- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L3201)

  **Форма вызова [`gb_strnlen`](../../docs/core_catalog/bindings/text.lm2#L3201):**

  ```lm2
  text\gb\strnlen(input_str input_max_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ffb6610e92d49c9f).

- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L3407)

  **Форма вызова [`gb_strrev`](../../docs/core_catalog/bindings/text.lm2#L3407):**

  ```lm2
  text\gb\strrev(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ff9f806096e28d68).

- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1235)

  **Форма вызова [`lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1235):**

  ```lm2
  text\ea_libc\lmx_ea_strcoll(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b424c41a817776bd).

- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1297)

  **Форма вызова [`lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1297):**

  ```lm2
  text\ea_libc\lmx_ea_strlen(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_0dafa6ac0fc5efb1).

- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1472)

  **Форма вызова [`lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1472):**

  ```lm2
  text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b65c4b69b25773d0).

- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1409)

  **Форма вызова [`lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1409):**

  ```lm2
  text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b87fbb57672d5fc6).

- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1246)

  **Форма вызова [`lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1246):**

  ```lm2
  text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a052a2f5cfd18d9c).

- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3516)

  Интернировать string.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3516):**

  ```lm2
  text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6ed903f5d6d05d4f).

- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3528)

  Переберите context и верните каждую string в нем.

  **Форма вызова [`lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3528):**

  ```lm2
  text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_e1a5f51567a009c5).

- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L3611)

  Уничтожьте необработанный lwc_string.

  **Форма вызова [`lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L3611):**

  ```lm2
  text\libwapcaplet\lwc_string_destroy(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_5c3711198e4ab1eb).

- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L3602)

  Увеличьте reference count на lwc_string.

  **Результат:** Строковый pointer, который будет использоваться в новой structure данных.

  **Пример из документации:**

  ```c
    myobject->str = lwc_string_ref(myparent->str);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L3602):**

  ```lm2
  text\libwapcaplet\lwc_string_ref(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_2f48884dda930af0).

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Шаблон вызова: `text\lwc_intern_string`

Интернирование трёх ASCII-байтов LMX и проверка сохранённых длины и содержимого.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_netsurf_extra_libwapcaplet_readonly_char_891b802b3e: s
        size_t: slen
        @@c.lwc_string: ret
        return: c.lwc_error
        run:
            return: text\lwc_intern_string(s slen ret)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `s` | Three readable ASCII bytes L,M,X. |
| `slen` | `3` — Byte count; input need not include a terminal NUL. |
| `ret` | Writable native lwc_string pointer slot initialized to null; retain the returned reference until checks finish. |

Условия этого примера:

- Admit the lwc_error projection; check and release the returned reference with lwc_string_unref after use.
- The intern table is shared state; follow the retained library ownership/concurrency contract rather than copying raw string pointers.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the stored string length through lwc_string_length or an admitted observer. | `3` |
| Compare the interned string data to exactly the three bytes LMX. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L62) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L89)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-classification"></a>
## Классы символов и регистр

Предикаты определяют класс символа: цифра, буква, пробел или знак. Байтовые и Unicode-интерфейсы принимают разные единицы; преобразование регистра следует правилам выбранного семейства.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | Проверяемый символ или исходная/целевая строка при изменении регистра; hash/ret получает результат соответствующего строкового запроса. |

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L7306)

  Запрос, является ли символ буквенным (буквой) или цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isalnum`](../../docs/core_catalog/bindings/text.lm2#L7306):**

  ```lm2
  text\sdl\isalnum(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2198) · [SDL_stdinc.h:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9bfb391305fb3ac).

- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L7313)

  Запрос, является ли символ буквенным (буквой).

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isalpha`](../../docs/core_catalog/bindings/text.lm2#L7313):**

  ```lm2
  text\sdl\isalpha(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2183) · [SDL_stdinc.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e645c52567fb6a75).

- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L7320)

  Сообщите, если символ пуст (пробел или табуляция).

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isblank`](../../docs/core_catalog/bindings/text.lm2#L7320):**

  ```lm2
  text\sdl\isblank(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2213) · [SDL_stdinc.h:2226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aefc4708b2ead90a).

- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L7327)

  Сообщите, является ли персонаж управляющим персонажем.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L7327):**

  ```lm2
  text\sdl\iscntrl(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2228) · [SDL_stdinc.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3839f39892d142).

- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L7334)

  Сообщите, является ли символ числовой цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isdigit`](../../docs/core_catalog/bindings/text.lm2#L7334):**

  ```lm2
  text\sdl\isdigit(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2243) · [SDL_stdinc.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49ec1769a1b6a84b).

- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L7341)

  Сообщает, является ли символ любым "printable", кроме пробела.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isgraph`](../../docs/core_catalog/bindings/text.lm2#L7341):**

  ```lm2
  text\sdl\isgraph(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2362) · [SDL_stdinc.h:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f69944795af7c45c).

- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L7348)

  Сообщить, если символ в нижнем регистре.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_islower`](../../docs/core_catalog/bindings/text.lm2#L7348):**

  ```lm2
  text\sdl\islower(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2328) · [SDL_stdinc.h:2341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2341)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dce6d7d93f491222).

- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L7355)

  Сообщите, если персонаж "printable".

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isprint`](../../docs/core_catalog/bindings/text.lm2#L7355):**

  ```lm2
  text\sdl\isprint(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2343) · [SDL_stdinc.h:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fb2598ea2d618c2).

- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L7362)

  Сообщить, является ли символ знаком препинания.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_ispunct`](../../docs/core_catalog/bindings/text.lm2#L7362):**

  ```lm2
  text\sdl\ispunct(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2273) · [SDL_stdinc.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_949dbb37f55efcb8).

- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L7369)

  Сообщить, является ли символ пробелом.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isspace`](../../docs/core_catalog/bindings/text.lm2#L7369):**

  ```lm2
  text\sdl\isspace(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2291) · [SDL_stdinc.h:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_139e67dc32d16993).

- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L7376)

  Сообщите, если символ находится в верхнем регистре.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isupper`](../../docs/core_catalog/bindings/text.lm2#L7376):**

  ```lm2
  text\sdl\isupper(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2313) · [SDL_stdinc.h:2326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b75543ca3c56666).

- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L7383)

  Сообщает, является ли символ шестнадцатеричной цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L7383):**

  ```lm2
  text\sdl\isxdigit(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2258) · [SDL_stdinc.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0462f057799f0c6).

- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L7191)

  Найдите в string UTF-8  первый instance определенной подстроки без учета регистра.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strcasestr`](../../docs/core_catalog/bindings/text.lm2#L7191):**

  ```lm2
  text\sdl\strcasestr(input_haystack input_needle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3336) · [SDL_stdinc.h:3362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3d2b4d83ffb1f3c).

- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L7390)

  Преобразуйте строчные английские буквы ASCII в строчные.

  **Результат:** версия x в нижнем регистре или x, если преобразование недоступно.

  **Форма вызова [`SDL_tolower`](../../docs/core_catalog/bindings/text.lm2#L7390):**

  ```lm2
  text\sdl\tolower(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2401) · [SDL_stdinc.h:2417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fac8fd49f6cb5dbe).

- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L7397)

  Преобразуйте строчные английские буквы ASCII в прописные.

  **Результат:** версия x с заглавной буквы или x, если преобразование недоступно.

  **Форма вызова [`SDL_toupper`](../../docs/core_catalog/bindings/text.lm2#L7397):**

  ```lm2
  text\sdl\toupper(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2383) · [SDL_stdinc.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46fb09b6926885c5).

- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L837)

  Удалить все пробелы из string

  **Результат:** pointer на нулевой ограничитель целевой string.

  **Форма вызова [`apr_collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L837):**

  ```lm2
  text\apr\collapse_spaces(input_dest input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L210) · [apr_strings.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac42ff0a28855383).

- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3416)

  Только ASCII

  **Форма вызова [`gb_str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3416):**

  ```lm2
  text\gb\str_to_lower(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ae75548ca9d4ef6b).

- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3421)

  **Форма вызова [`gb_str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3421):**

  ```lm2
  text\gb\str_to_upper(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2aa812a11733b99e).

- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3045)

  **Форма вызова [`gb_string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3045):**

  ```lm2
  text\gb\string_available_space(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_78e6105312da72fc).

- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3129)

  **Форма вызова [`gb_string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3129):**

  ```lm2
  text\gb\string_make_space_for(input_str input_add_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_13fffaa52c3e8748).

- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1307)

  **Форма вызова [`lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1307):**

  ```lm2
  text\ea_libc\lmx_ea_isalnum(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e5bc4b24504078cb).

- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1312)

  **Форма вызова [`lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1312):**

  ```lm2
  text\ea_libc\lmx_ea_isalpha(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3b4535afa504ce1c).

- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1317)

  **Форма вызова [`lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1317):**

  ```lm2
  text\ea_libc\lmx_ea_isascii(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_cd2e82028847f303).

- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1322)

  **Форма вызова [`lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1322):**

  ```lm2
  text\ea_libc\lmx_ea_isblank(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_387a25d37a5c0768).

- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1327)

  **Форма вызова [`lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1327):**

  ```lm2
  text\ea_libc\lmx_ea_iscntrl(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_68c5efc446c2355c).

- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1332)

  **Форма вызова [`lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1332):**

  ```lm2
  text\ea_libc\lmx_ea_isdigit(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_9a2aed75c5c48fc4).

- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1337)

  **Форма вызова [`lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1337):**

  ```lm2
  text\ea_libc\lmx_ea_isgraph(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_88d2a49b6601dc3d).

- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1342)

  **Форма вызова [`lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1342):**

  ```lm2
  text\ea_libc\lmx_ea_islower(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_dae5ed49158f2718).

- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1347)

  **Форма вызова [`lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1347):**

  ```lm2
  text\ea_libc\lmx_ea_isprint(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_444249b92f83877b).

- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1352)

  **Форма вызова [`lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1352):**

  ```lm2
  text\ea_libc\lmx_ea_ispunct(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4837bc69ae28d6db).

- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1357)

  **Форма вызова [`lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1357):**

  ```lm2
  text\ea_libc\lmx_ea_isspace(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_70b7e7aaec43040c).

- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1362)

  **Форма вызова [`lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1362):**

  ```lm2
  text\ea_libc\lmx_ea_isupper(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c06fee2119988cf1).

- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1367)

  **Форма вызова [`lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1367):**

  ```lm2
  text\ea_libc\lmx_ea_isxdigit(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a0ad1e46f99deb5a).

- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1372)

  **Форма вызова [`lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1372):**

  ```lm2
  text\ea_libc\lmx_ea_toascii(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_83bf3228014ee731).

- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1377)

  **Форма вызова [`lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1377):**

  ```lm2
  text\ea_libc\lmx_ea_tolower(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_5ade8e04ec5676be).

- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1382)

  **Форма вызова [`lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1382):**

  ```lm2
  text\ea_libc\lmx_ea_toupper(input_ch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_d2556c868cc855f7).

- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3542)

  Получите хэш-значение для безрегистрового содержимого string.

  **Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3542):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_7995c4ac604c4f7b).

- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L3572)

  Получите строчную букву lwc_string от заданного lwc_string.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L3572):**

  ```lm2
  text\libwapcaplet\lwc_string_tolower(input_str input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_f0ca87d2c53bdd5c).

<a id="purpose-comparison"></a>
## Сравнение и поиск

Сравнение определяет порядок строк, поиск — позицию символа или подстроки. Варианты с ограничением длины читают заданный диапазон; регистронезависимое сравнение выбирают явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Сравниваемые строки, искомый символ или множество разрешённых/запрещённых символов. Flags выбирает режим сопоставления, matchlength получает длину найденного участка. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L7224)

  Сравните две string UTF-8  с нулевым завершением, без учета регистра.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L7224):**

  ```lm2
  text\sdl\strcasecmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3886) · [SDL_stdinc.h:3912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c5412a4a933e780).

- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L7499)

  Найдите в string первый instance определенного byte.

  **Результат:** pointer на первый instance `c` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strchr`](../../docs/core_catalog/bindings/text.lm2#L7499):**

  ```lm2
  text\sdl\strchr(input_str input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3254) · [SDL_stdinc.h:3272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae8d062bc7667be0).

- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L7233)

  Сравните две string UTF-8  с нулевым завершением.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strcmp`](../../docs/core_catalog/bindings/text.lm2#L7233):**

  ```lm2
  text\sdl\strcmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3836) · [SDL_stdinc.h:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbd3656442acc778).

- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L7475)

  Сравните две string UTF-8  без учета регистра, вплоть до количества byte.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L7475):**

  ```lm2
  text\sdl\strncasecmp(input_str1 input_str2 input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3915) · [SDL_stdinc.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_562063819a1d6e7e).

- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L7485)

  Сравните две string UTF-8  длиной до нескольких byte.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strncmp`](../../docs/core_catalog/bindings/text.lm2#L7485):**

  ```lm2
  text\sdl\strncmp(input_str1 input_str2 input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3856) · [SDL_stdinc.h:3884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e444bc77700641b0).

- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L7507)

  Найдите в string последний instance определенного byte.

  **Результат:** pointer на последний instance `c` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strrchr`](../../docs/core_catalog/bindings/text.lm2#L7507):**

  ```lm2
  text\sdl\strrchr(input_str input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3274) · [SDL_stdinc.h:3291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37898827164a8027).

- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L7199)

  Найдите в string первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strstr`](../../docs/core_catalog/bindings/text.lm2#L7199):**

  ```lm2
  text\sdl\strstr(input_haystack input_needle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3293) · [SDL_stdinc.h:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abe86cc98825c506).

- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L98)

  Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

  **Форма вызова [`apr_cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L98):**

  ```lm2
  text\apr\cstr_casecmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L149) · [apr_cstr.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_44941b95dfee448e).

- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L181)

  Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

  **Форма вызова [`apr_cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L181):**

  ```lm2
  text\apr\cstr_casecmpn(input_str1 input_str2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L163) · [apr_cstr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_25c75f872f774a49).

- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L157)

  Возвращает `TRUE`, если `str` соответствует любому из элементов `list`, списка из нуля или более шаблонов glob.

  **Форма вызова [`apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L157):**

  ```lm2
  text\apr\cstr_match_glob_list(input_str input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L99) · [apr_cstr.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62136220c38a4d21).

- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L164)

  Возвращает `TRUE` тогда и только тогда, когда `str` точно соответствует любому из элементов `list.`.

  **Форма вызова [`apr_cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L164):**

  ```lm2
  text\apr\cstr_match_list(input_str input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L107) · [apr_cstr.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a7de0f68b5cca661).

- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L199)

  Попробуйте сопоставить string с заданным шаблоном, верните APR_SUCCESS, если соответствует, иначе верните APR_FNM_NOMATCH. Обратите внимание, что не существует такого понятия, как незаконный шаблон.

  **Форма вызова [`apr_fnmatch`](../../docs/core_catalog/bindings/text.lm2#L199):**

  ```lm2
  text\apr\fnmatch(input_pattern input_strings input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_fnmatch.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L65) · [apr_fnmatch.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c503ed2843a35086).

- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L84)

  Определите, является ли данный шаблон регулярным выражением.

  **Результат:** ненулевое значение, если в шаблоне есть какие-либо символы-шарики

  **Форма вызова [`apr_fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L84):**

  ```lm2
  text\apr\fnmatch_test(input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_fnmatch.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L123) · [apr_fnmatch.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_02268407ea42fabc).

- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L252)

  Найдите в каталоге все файлы, соответствующие указанному шаблону. Возвращенный array может быть пустым, даже если был возвращен APR_SUCCESS.

  **Результат:** APR_SUCCESS, если ошибок обработки не произошло, в противном случае error code APR.

  **Форма вызова [`apr_match_glob`](../../docs/core_catalog/bindings/text.lm2#L252):**

  ```lm2
  text\apr\match_glob(input_dir_pattern input_result input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_fnmatch.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L130) · [apr_fnmatch.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1b1e1cff6f6941f6).

- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L30)

  Выполните сравнение двух string в естественном порядке, игнорируя регистр string.

  **Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

  **Форма вызова [`apr_strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L30):**

  ```lm2
  text\apr\strnatcasecmp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L78) · [apr_strings.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_632ed7047bb42203).

- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L39)

  Выполните естественное сравнение двух string.

  **Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

  **Форма вызова [`apr_strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L39):**

  ```lm2
  text\apr\strnatcmp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L68) · [apr_strings.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4e856cdebc56894).

- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L2988)

  **Форма вызова [`gb_strcmp`](../../docs/core_catalog/bindings/text.lm2#L2988):**

  ```lm2
  text\gb\strcmp(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1d5586ee8f9f0df3).

- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3031)

  **Форма вызова [`gb_string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3031):**

  ```lm2
  text\gb\string_are_equal(input_lhs input_rhs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8697b21451608327).

- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L3215)

  **Форма вызова [`gb_strncmp`](../../docs/core_catalog/bindings/text.lm2#L3215):**

  ```lm2
  text\gb\strncmp(input_s1 input_s2 input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_608a47ff2673f4f5).

- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1421)

  **Форма вызова [`lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1421):**

  ```lm2
  text\ea_libc\lmx_ea_strchr(input_s input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3a6fd19398f31ffe).

- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1427)

  **Форма вызова [`lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1427):**

  ```lm2
  text\ea_libc\lmx_ea_strchrnul(input_s input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_0d5d07337858b7a6).

- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1229)

  **Форма вызова [`lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1229):**

  ```lm2
  text\ea_libc\lmx_ea_strcmp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_f16b3223a7de23a8).

- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1279)

  **Форма вызова [`lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1279):**

  ```lm2
  text\ea_libc\lmx_ea_strcspn(input_s input_reject)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4b4594aaf822e48b).

- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1396)

  **Форма вызова [`lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1396):**

  ```lm2
  text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_893acb003324ce93).

- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1433)

  **Форма вызова [`lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1433):**

  ```lm2
  text\ea_libc\lmx_ea_strrchr(input_s input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_fe23867f572ba5f5).

- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1257)

  **Форма вызова [`lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1257):**

  ```lm2
  text\ea_libc\lmx_ea_strspn(input_s input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4727878fa1459595).

- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1268)

  **Форма вызова [`lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1268):**

  ```lm2
  text\ea_libc\lmx_ea_strstr(input_s input_needle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_aed8f20708db2b49).

- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3558)

  Проверьте, равны ли две интернированные string без учета регистра.

  **Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3558):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_f546403665630b2b).

- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L8313)

  Скомпилируйте шаблон string регулярного выражения в array regex_t.

  **Форма вызова [`re_compile`](../../docs/core_catalog/bindings/text.lm2#L8313):**

  ```lm2
  text\tiny_regex_c\re_compile(input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_857e86208a906625).

- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L8328)

  Найдите совпадения с шаблоном txt внутри текста (сначала скомпилируется автоматически).

  **Форма вызова [`re_match`](../../docs/core_catalog/bindings/text.lm2#L8328):**

  ```lm2
  text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_25f09bf8f4ed9160).

- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L8343)

  Найдите совпадения скомпилированного шаблона внутри текста.

  **Форма вызова [`re_matchp`](../../docs/core_catalog/bindings/text.lm2#L8343):**

  ```lm2
  text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_c96d28a23380a292).

<a id="example-capi_25f09bf8f4ed9160"></a>
### Шаблон вызова: `text\re_match`

Поиск a+ в caaab: смещение 1, длина 3 байта.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601: pattern
        c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601: text
        @int: matchlength
        return: int
        run:
            return: text\re_match(pattern text matchlength)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pattern` | NUL-terminated ASCII regular expression "a+". |
| `text` | NUL-terminated ASCII text "caaab". |
| `matchlength` | Writable native int initialized to a sentinel before the call. |

Условия этого примера:

- Serialize overlapping uses of this implementation or use separate isolated instances; re_compile uses static storage.

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe the native int written through matchlength. | `3` |

[Пример LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L59) · [Проверка LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L80)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-editing"></a>
## Копирование, соединение и изменение

Копирование и соединение требуют достаточной ёмкости назначения. Функции выделения возвращают новый буфер, а ограниченные варианты отдельно сообщают длину или оставшееся место по своему контракту.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Назначение и источники копирования/соединения с длинами. Vec/nvec задаёт набор частей; sep_chars и chop_whitespace управляют разделением и обрезкой. |

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L7261)

  Выделить копию string.

  **Результат:** pointer на вновь выделенную string.

  **Форма вызова [`SDL_strdup`](../../docs/core_catalog/bindings/text.lm2#L7261):**

  ```lm2
  text\sdl\strdup(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3148) · [SDL_stdinc.h:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61e0d5479bf73690).

- [`text\strlcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e)

  Объединить string.

  **Результат:** длина (в символах, исключая нулевой признак) string в `dst` плюс длина `src`.

  **Форма вызова `SDL_strlcat`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  Источник: [SDL_stdinc.h:3120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3120) · [SDL_stdinc.h:3146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d8465f49144ab5e).

- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2)

  Скопируйте string.

  **Результат:** длина (в символах, исключая нулевой знак-терминатор) `src`.

  **Форма вызова `SDL_strlcpy`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  Источник: [SDL_stdinc.h:3063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3063) · [SDL_stdinc.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bfecf8331e20cb2).

- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L7605)

  Выделите копию string длиной до n символов.

  **Результат:** pointer на вновь выделенную string.

  **Форма вызова [`SDL_strndup`](../../docs/core_catalog/bindings/text.lm2#L7605):**

  ```lm2
  text\sdl\strndup(input_str input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3166) · [SDL_stdinc.h:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4b97f2346d72da).

- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L1002)

  Скопируйте до dst_size символов из src в dst; не копирует терминатор NUL в src, но всегда завершает dst с помощью NUL, несмотря ни на что.

  **Результат:** pointer на признак конца NUL string назначения, dst

  **Форма вызова [`apr_cpystrn`](../../docs/core_catalog/bindings/text.lm2#L1002):**

  ```lm2
  text\apr\cpystrn(input_dst input_src input_dst_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L185) · [apr_strings.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_19c1783d5f276695).

- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L355)

  Аналогично apr_cstr_split(), но добавляется к существующему `array` вместо создания нового. Выделите скопированные подстроки в `pool` (т. е. вызывающая сторона решает, передавать ли `array`->pool как `pool` или нет).

  **Форма вызова [`apr_cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L355):**

  ```lm2
  text\apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L86) · [apr_cstr.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fb196e7cfc44af2c).

- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L706)

  Дублировать блок memory.

  **Результат:** Новый блок memory или NULL, если m == NULL.

  **Форма вызова [`apr_pmemdup`](../../docs/core_catalog/bindings/text.lm2#L706):**

  ```lm2
  text\apr\pmemdup(input_p input_m input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L127) · [apr_strings.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f54519932b76938a).

- [`text\pstrcat`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade)

  Объединение нескольких string с выделением memory из пула... string для объединения. Последняя string должна быть NULL.

  **Результат:** Новая string

  **Форма вызова `apr_pstrcat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [apr_strings.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L141) · [apr_strings.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57214cabfddf0ade).

- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L690)

  Объединить несколько string, указанных в векторе в стиле writev.

  **Результат:** Новая string

  **Форма вызова [`apr_pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L690):**

  ```lm2
  text\apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L153) · [apr_strings.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5d4ac8c23534e143).

- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L533)

  дублировать string в memory, выделенную из пула

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrdup`](../../docs/core_catalog/bindings/text.lm2#L533):**

  ```lm2
  text\apr\pstrdup(input_p input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L89) · [apr_strings.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_10bbc57a0873c1a0).

- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L551)

  Создайте string с нулевым завершением, скопировав последовательность символов и добавив нулевой byte. Это более быстрая альтернатива apr_pstrndup(), которую можно использовать, когда вы знаете, что дублируемая string действительно содержит 'n' или более символов. Если string может содержать меньше символов, используйте apr_pstrndup().

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L551):**

  ```lm2
  text\apr\pstrmemdup(input_p input_s input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L97) · [apr_strings.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70c18b1ef91f5938).

- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L562)

  Дублировать не более n символов string в memory, выделенную из пула; новая string будет завершаться NUL. Объем memory, выделенной из пула, равен длине возвращаемой string, включая терминатор NUL.

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrndup`](../../docs/core_catalog/bindings/text.lm2#L562):**

  ```lm2
  text\apr\pstrndup(input_p input_s input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L115) · [apr_strings.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3fc2951dc009fa86).

- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L3328)

  **Форма вызова [`gb_str_concat`](../../docs/core_catalog/bindings/text.lm2#L3328):**

  ```lm2
  text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_767bad30d6031f5e).

- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L3356)

  **Форма вызова [`gb_strcpy`](../../docs/core_catalog/bindings/text.lm2#L3356):**

  ```lm2
  text\gb\strcpy(input_dest input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a552847d2b016ece).

- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3040)

  **Форма вызова [`gb_string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3040):**

  ```lm2
  text\gb\string_allocation_size(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7ee94d32bf1689aa).

- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L3175)

  **Форма вызова [`gb_string_append`](../../docs/core_catalog/bindings/text.lm2#L3175):**

  ```lm2
  text\gb\string_append(input_str input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7e4aad9d53d1a70b).

- [`text\string_append_fmt`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720)

  **Форма вызова `gb_string_append_fmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_65b4a0d41341f720).

- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3189)

  **Форма вызова [`gb_string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3189):**

  ```lm2
  text\gb\string_append_length(input_str input_other input_num_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_606c6d997b2cd81f).

- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3163)

  **Форма вызова [`gb_string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3163):**

  ```lm2
  text\gb\string_appendc(input_str input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1a8916caeac40b05).

- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3091)

  **Форма вызова [`gb_string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3091):**

  ```lm2
  text\gb\string_duplicate(input_a input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f0ec5dc28dff3e1d).

- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L3152)

  **Форма вызова [`gb_string_trim`](../../docs/core_catalog/bindings/text.lm2#L3152):**

  ```lm2
  text\gb\string_trim(input_str input_cut_set)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_12c22550d462ce20).

- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L2963)

  **Форма вызова [`gb_string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L2963):**

  ```lm2
  text\gb\string_trim_space(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_40565e9e92a13e7c).

- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3383)

  **Форма вызова [`gb_strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3383):**

  ```lm2
  text\gb\strlcpy(input_dest input_source input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0d1429514e532727).

- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L3370)

  **Форма вызова [`gb_strncpy`](../../docs/core_catalog/bindings/text.lm2#L3370):**

  ```lm2
  text\gb\strncpy(input_dest input_source input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6a7064eff66fc27a).

- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1288)

  **Форма вызова [`lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1288):**

  ```lm2
  text\ea_libc\lmx_ea_strdup(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4c096699a7ad0c90).

- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1483)

  **Форма вызова [`lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1483):**

  ```lm2
  text\ea_libc\lmx_ea_strndup(input_s input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_af70e9b7496fadeb).

- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L3590)

  Интернировать подстроку.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L3590):**

  ```lm2
  text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6572edc5705ca087).

<a id="purpose-tokenization"></a>
## Разделение и разбор

Разбиение выделяет части строки по разделителям. Экранирование готовит текст для конкретного формата — URI, XML, shell или LDAP; его правила выбирают по месту последующего использования.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `len`, `slen`, `srclen`, `bufsize` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Результат экранирования/разбора, символы и флаги выбранного формата. Sep задаёт разделитель, token_context/cont сохраняет позицию между вызовами разбиения. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L216)

  Разделите `input` на подстроки, интерпретируя любой char из `sep` как разделитель token.

  **Форма вызова [`apr_cstr_split`](../../docs/core_catalog/bindings/text.lm2#L216):**

  ```lm2
  text\apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L65) · [apr_cstr.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_da04f6f860128155).

- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L267)

  Получите следующий token из `*str`, интерпретируя любой char из `sep` как разделитель token. Разделители в начале `str` будут пропущены. Возвращает pointer на начало первого token в `*str` или NULL, если token не осталось. Изменяет `str` таким образом, что следующий вызов вернет следующий token.

  **Форма вызова [`apr_cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L267):**

  ```lm2
  text\apr\cstr_tokenize(input_sep input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L114) · [apr_cstr.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a61220feb4e1dbd6).

- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L964)

  Экранирование управляющих символов в строке, как это выполняется командой оболочки 'echo'. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_echo`](../../docs/core_catalog/bindings/text.lm2#L964):**

  ```lm2
  text\apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L303) · [apr_escape.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c75ccc117ee11c48).

- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L984)

  Примените кодировку объекта к string. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_entity`](../../docs/core_catalog/bindings/text.lm2#L984):**

  ```lm2
  text\apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L237) · [apr_escape.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f75cd60bbac14859).

- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1040)

  Преобразование двоичных данных в шестнадцатеричную кодировку.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

  **Форма вызова [`apr_escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1040):**

  ```lm2
  text\apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L345) · [apr_escape.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9feb97c3afad6cd3).

- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1060)

  Примените экранирование LDAP к двоичным данным. Символы из RFC4514 и RFC4515 экранируются своими шестнадцатеричными эквивалентами.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

  **Форма вызова [`apr_escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1060):**

  ```lm2
  text\apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L397) · [apr_escape.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce0dbe7f794cfc9d).

- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L943)

  Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808. Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_path`](../../docs/core_catalog/bindings/text.lm2#L943):**

  ```lm2
  text\apr\escape_path(input_escaped input_path input_slen input_partial input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L168) · [apr_escape.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1776000e12102593).

- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L880)

  Выход из сегмента пути, как определено в RFC1808.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L880):**

  ```lm2
  text\apr\escape_path_segment(input_escaped input_str input_slen input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L144) · [apr_escape.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_72e952d197f1cf64).

- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L890)

  Выполните экранирование оболочки для предоставленной string.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_shell`](../../docs/core_catalog/bindings/text.lm2#L890):**

  ```lm2
  text\apr\escape_shell(input_escaped input_str input_slen input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L73) · [apr_escape.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0460221c9d7632a6).

- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L900)

  Урленкодируйте string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1..

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или если движение было NULL.

  **Форма вызова [`apr_escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L900):**

  ```lm2
  text\apr\escape_urlencoded(input_escaped input_str input_slen input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L211) · [apr_escape.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bab85f5ed6b14f12).

- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L403)

  Разберите параметры, инициализированные apr_getopt_init().

  **Результат:** При выходе есть четыре потенциальных значения статуса. Они:

  APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

  **Форма вызова [`apr_getopt`](../../docs/core_catalog/bindings/text.lm2#L403):**

  ```lm2
  text\apr\getopt(input_os input_opts input_option_ch input_option_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_getopt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L106) · [apr_getopt.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb3298ea05feb940).

- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1092)

  Инициализируйте argument для анализа с помощью apr_getopt(). argument 3 и 4 чаще всего представляют собой argc и argv из main(argc, argv). Параметр (*os)->errfn инициализируется значением fprintf(stderr..., но может быть переопределен.

  **Форма вызова [`apr_getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1092):**

  ```lm2
  text\apr\getopt_init(input_os input_cont input_argc input_argv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_getopt.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L94) · [apr_getopt.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d9d7b53a30c3592).

- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L382)

  Анализируйте параметры, инициализированные функцией apr_getopt_init(), принимая длинные параметры, начинающиеся с "--", в дополнение к односимвольным параметрам, начинающимся с "-".

  **Результат:** При выходе есть четыре потенциальных значения статуса.   Они:

  APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

  Когда возвращается APR_SUCCESS, os->ind возвращает index первого argument, не являющегося опцией.  В случае ошибки сообщение будет выведено на стандартный вывод, если для параметра os->err установлено значение 0.  Если для os->interleave установлено ненулевое значение, параметры могут идти после argument, а os->argv будет переставлен так, чтобы в конце оставались argument, не являющиеся параметрами (исходный argv не затрагивается).

  **Форма вызова [`apr_getopt_long`](../../docs/core_catalog/bindings/text.lm2#L382):**

  ```lm2
  text\apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_getopt.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L125) · [apr_getopt.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0c1366c721fc4af2).

- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L233)

  Отобразите приглашение и прочитайте пароль со стандартного ввода. Если введенный пароль необходимо обрезать, чтобы он поместился в предоставленный buffer, будет возвращен APR_ENAMETOOLONG. Обратите внимание, что параметр bufsize передается по ссылке без причины; его значение никогда не будет изменено function apr_password_get().

  **Форма вызова [`apr_password_get`](../../docs/core_catalog/bindings/text.lm2#L233):**

  ```lm2
  text\apr\password_get(input_prompt input_pwbuf input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_lib.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L178) · [apr_lib.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08b2fd8c4cf62db8).

- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L613)

  Экранируйте управляющие символы в строке, как это выполняется командой оболочки 'echo', и возвращайте результаты из пула. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L613):**

  ```lm2
  text\apr\pescape_echo(input_p input_str input_quote)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L325) · [apr_escape.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_439c88530ec57253).

- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L631)

  Примените кодировку объекта к string, возвращая результат из пула. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L631):**

  ```lm2
  text\apr\pescape_entity(input_p input_str input_toasc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L256) · [apr_escape.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef04623a076492de).

- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L743)

  Преобразуйте двоичные данные в шестнадцатеричную кодировку и возвращайте результаты из пула.

  **Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

  **Форма вызова [`apr_pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L743):**

  ```lm2
  text\apr\pescape_hex(input_p input_src input_slen input_colon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L357) · [apr_escape.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8026b71bc847ee57).

- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L725)

  Примените экранирование LDAP к двоичным данным и верните результаты из пула. Символы из RFC4514 и RFC4515 экранируются их шестнадцатеричными эквивалентами.

  **Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

  **Форма вызова [`apr_pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L725):**

  ```lm2
  text\apr\pescape_ldap(input_p input_src input_slen input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L411) · [apr_escape.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_98649d336583e089).

- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L595)

  Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808, возвращая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

  **Форма вызова [`apr_pescape_path`](../../docs/core_catalog/bindings/text.lm2#L595):**

  ```lm2
  text\apr\pescape_path(input_p input_str input_partial)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L190) · [apr_escape.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67f6e595732efb9f).

- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L489)

  Выход из сегмента пути, как определено в RFC1808, с возвратом результата из пула.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L489):**

  ```lm2
  text\apr\pescape_path_segment(input_p input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L157) · [apr_escape.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5ec4c2fc29c4905b).

- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L498)

  Выполните экранирование оболочки для предоставленной string, вернув результат из пула.

  **Результат:** закодированная string, выделенная из пула, или исходная string, если не было экранирования или string была NULL.

  **Форма вызова [`apr_pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L498):**

  ```lm2
  text\apr\pescape_shell(input_p input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L88) · [apr_escape.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e3f5be933867d5a9).

- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L508)

  Urlencode — string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1,, возвращающая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

  **Форма вызова [`apr_pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L508):**

  ```lm2
  text\apr\pescape_urlencoded(input_p input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L225) · [apr_escape.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f4f6874bb5ca484).

- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L520)

  Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L520):**

  ```lm2
  text\apr\punescape_entity(input_p input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L288) · [apr_escape.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfd8f651bff7f9bf).

- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L672)

  Преобразуйте шестнадцатеричную кодировку в двоичные данные и верните результаты из пула. Если между парами шестнадцатеричных цифр появляется символ двоеточия, он будет проигнорирован.

  **Результат:** buffer, выделенный из пула в случае успеха, или NULL, если src был NULL, или присутствовал неверный символ.

  **Форма вызова [`apr_punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L672):**

  ```lm2
  text\apr\punescape_hex(input_p input_str input_colon input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L383) · [apr_escape.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4b6935b0cc14a460).

- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L653)

  Отменяет экранирование URL, оставляя зарезервированные символы нетронутыми и возвращая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если никакие символы не декодированы, или NULL, если найдена неверная escape-последовательность или если найден символ в запрещенном списке, или если исходная string была NULL.

  **Форма вызова [`apr_punescape_url`](../../docs/core_catalog/bindings/text.lm2#L653):**

  ```lm2
  text\apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L124) · [apr_escape.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8911c3512dc69be3).

- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L302)

  Преобразуйте argument программы из одной string в array string, заканчивающийся pointer NULL.

  **Форма вызова [`apr_tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L302):**

  ```lm2
  text\apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L219) · [apr_strings.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3ee8a3f6ef50feaa).

- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L920)

  Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L920):**

  ```lm2
  text\apr\unescape_entity(input_unescaped input_str input_slen input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L270) · [apr_escape.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a15ab67580cd2856).

- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L336)

  Преобразование шестнадцатеричной string в двоичные данные.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL, или APR_BADCH, если присутствует нешестнадцатеричный символ.

  **Форма вызова [`apr_unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L336):**

  ```lm2
  text\apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L370) · [apr_escape.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_322dab08ab10f540).

- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L862)

  Удаляет экранирование URL, оставляя зарезервированные символы нетронутыми.

  **Результат:** APR_SUCCESS в случае успеха, APR_NOTFOUND, если символы не декодированы или string имеет вид NULL, APR_EINVAL , если найдена неверная escape-последовательность, APR_BADCH, если найден символ в запрещенном списке.

  **Форма вызова [`apr_unescape_url`](../../docs/core_catalog/bindings/text.lm2#L862):**

  ```lm2
  text\apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_escape.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L103) · [apr_escape.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9a334432cc364e84).

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

Число можно записать в строку или разобрать из неё с выбранным основанием и форматом. Ryū поддерживает кратчайшую запись, восстанавливающую исходное floating-point значение, и варианты с заданной точностью. Длина результата и завершающий NUL задаются интерфейсом.

### Разбор чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `text`, `src` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Основание числа, место конца разбора и допустимые границы. Delim/saveptr/state обслуживают отдельные операции последовательного разбиения текста. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L7272)

  Разберите `double` из string.

  **Результат:** разобранный `double`.

  **Форма вызова [`SDL_atof`](../../docs/core_catalog/bindings/text.lm2#L7272):**

  ```lm2
  text\sdl\atof(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3648) · [SDL_stdinc.h:3668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0777016e825c90a8).

- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L7283)

  Разберите `int` из string.

  **Результат:** разобранный `int`.

  **Форма вызова [`SDL_atoi`](../../docs/core_catalog/bindings/text.lm2#L7283):**

  ```lm2
  text\sdl\atoi(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3625) · [SDL_stdinc.h:3646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7407eab5e5593636).

- [`text\sscanf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f)

  Это работает точно так же, как sscanf(), но не требует доступа к среде выполнения C.

  **Результат:** количество элементов, соответствующих string format.

  **Форма вызова `SDL_sscanf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_stdinc.h:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4092) · [SDL_stdinc.h:4107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f03b9f72039052f).

- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L7522)

  Разберите `double` из string.

  **Результат:** проанализированный `double` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtod`](../../docs/core_catalog/bindings/text.lm2#L7522):**

  ```lm2
  text\sdl\strtod(input_str input_endp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3807) · [SDL_stdinc.h:3834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3834)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afbb07ff70dd9296).

- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L7698)

  Это работает точно так же, как strtok_r(), но не требует доступа к среде выполнения C.

  **Результат:** pointer на следующий token или NULL, если token не осталось.

  **Форма вызова [`SDL_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L7698):**

  ```lm2
  text\sdl\strtok_r(input_str input_delim input_saveptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3364) · [SDL_stdinc.h:3391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbc7a0273498042f).

- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L7591)

  Разберите `long` из string.

  **Результат:** проанализированный `long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtol`](../../docs/core_catalog/bindings/text.lm2#L7591):**

  ```lm2
  text\sdl\strtol(input_str input_endp input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3670) · [SDL_stdinc.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a73dd07805b93c9).

- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L7540)

  Разберите `long long` из string.

  **Результат:** проанализированный `long long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoll`](../../docs/core_catalog/bindings/text.lm2#L7540):**

  ```lm2
  text\sdl\strtoll(input_str input_endp input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3739) · [SDL_stdinc.h:3770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c20edce08038cb6b).

- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L7557)

  Разберите `unsigned long` из string.

  **Результат:** проанализированный `unsigned long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoul`](../../docs/core_catalog/bindings/text.lm2#L7557):**

  ```lm2
  text\sdl\strtoul(input_str input_endp input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3704) · [SDL_stdinc.h:3735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_302ef9ea76893ffa).

- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L7574)

  Разберите `unsigned long long` из string.

  **Результат:** проанализированный `unsigned long long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoull`](../../docs/core_catalog/bindings/text.lm2#L7574):**

  ```lm2
  text\sdl\strtoull(input_str input_endp input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3772) · [SDL_stdinc.h:3804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bfa45d3c0e5a30c).

- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L7443)

  Это работает точно так же, как vsscanf(), но не требует доступа к среде выполнения C.

  **Результат:** количество элементов, соответствующих string format.

  **Форма вызова [`SDL_vsscanf`](../../docs/core_catalog/bindings/text.lm2#L7443):**

  ```lm2
  text\sdl\vsscanf(input_text input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_string.c:1442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L1442) · [SDL_stdinc.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7b793038ed1152f).

- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L51)

  проанализировать числовую string по основанию 10 в числовое значение 64-bit. Эквивалент apr_strtoi64(buf, (char**)NULL, 10).

  **Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

  **Форма вызова [`apr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L51):**

  ```lm2
  text\apr\atoi64(input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L355) · [apr_strings.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1816d53010ddb39e).

- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1074)

  Разберите string C `str` в битовое число 32 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1074):**

  ```lm2
  text\apr\cstr_atoi(input_n input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L214) · [apr_cstr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_34cd3dcb19149a75).

- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L417)

  Разберите string C `str` в битовое число 64 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L417):**

  ```lm2
  text\apr\cstr_atoi64(input_n input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L203) · [apr_cstr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cfe5c5a79504024b).

- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L438)

  Разберите string C `str` в битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

  **Форма вызова [`apr_cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L438):**

  ```lm2
  text\apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L179) · [apr_cstr.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67a569395887c8c2).

- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L792)

  Разберите string C `str` в unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

  **Форма вызова [`apr_cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L792):**

  ```lm2
  text\apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_cstr.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L225) · [apr_cstr.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_edd19154dbe31d33).

- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L460)

  Преобразуйте числовую string в числовое значение apr_off_t. *безопасность type концевых разрывов; где *buf — константа, *end необходимо объявить как const в APR 2.0

  **Форма вызова [`apr_strtoff`](../../docs/core_catalog/bindings/text.lm2#L460):**

  ```lm2
  text\apr\strtoff(input_offset input_buf input_end input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L319) · [apr_strings.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dd159736f622e34).

- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L287)

  проанализировать числовую string в числовое значение 64-bit

  **Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

  **Форма вызова [`apr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L287):**

  ```lm2
  text\apr\strtoi64(input_buf input_end input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L338) · [apr_strings.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_512a8872340ea112).

- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L1020)

  Разделите string на отдельные token с нулевым завершением. token в string разделяются одним или несколькими символами из argument sep.

  **Результат:** Следующий token из string

  **Форма вызова [`apr_strtok`](../../docs/core_catalog/bindings/text.lm2#L1020):**

  ```lm2
  text\apr\strtok(input_str input_sep input_last)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L230) · [apr_strings.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d47d5b4be968b85e).

- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L3397)

  **Форма вызова [`gb_strtok`](../../docs/core_catalog/bindings/text.lm2#L3397):**

  ```lm2
  text\gb\strtok(input_output input_src input_delimit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_03c141618fd14d3b).

- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1495)

  **Форма вызова [`lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1495):**

  ```lm2
  text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c386dfe19cc64895).

- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1509)

  **Форма вызова [`lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1509):**

  ```lm2
  text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c9c6d0a2e021197d).

- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1447)

  **Форма вызова [`lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1447):**

  ```lm2
  text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_200a47fe616baea8).

- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1460)

  **Форма вызова [`lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1460):**

  ```lm2
  text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6d1f6cefc50d5e7f).

### Кратчайшие и точные десятичные формы

| Аргументы | Назначение и использование |
| --- | --- |
| `result`, `d`, `f`, `precision` | Преобразуемое floating-point число и буфер результата Ryū. Precision задаёт число десятичных разрядов у fixed/exp-вариантов; кратчайшие варианты выбирают запись автоматически. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L7065)

  **Форма вызова [`d2exp`](../../docs/core_catalog/bindings/text.lm2#L7065):**

  ```lm2
  text\ryu\d2exp(input_d input_precision)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_11025e2f6345f24a).

- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L7104)

  **Форма вызова [`d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L7104):**

  ```lm2
  text\ryu\d2exp_buffered(input_d input_precision input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_77ce8f061c5aaffe).

- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7085)

  **Форма вызова [`d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7085):**

  ```lm2
  text\ryu\d2exp_buffered_n(input_d input_precision input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_cdbcbe22a8a84fae).

- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L7071)

  **Форма вызова [`d2fixed`](../../docs/core_catalog/bindings/text.lm2#L7071):**

  ```lm2
  text\ryu\d2fixed(input_d input_precision)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_b5fb26a82ffe72f5).

- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L7111)

  **Форма вызова [`d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L7111):**

  ```lm2
  text\ryu\d2fixed_buffered(input_d input_precision input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_72fc51554d93895d).

- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7092)

  **Форма вызова [`d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7092):**

  ```lm2
  text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_186a896bcd88ac05).

- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L7043)

  **Форма вызова [`d2s`](../../docs/core_catalog/bindings/text.lm2#L7043):**

  ```lm2
  text\ryu\d2s(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_fd0a3185c5797f11).

- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7133)

  **Форма вызова [`d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7133):**

  ```lm2
  text\ryu\d2s_buffered(input_f input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_ff5cc0f5708b61df).

- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7123)

  **Форма вызова [`d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7123):**

  ```lm2
  text\ryu\d2s_buffered_n(input_f input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_03546f11cfae0158).

- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L7053)

  **Форма вызова [`f2s`](../../docs/core_catalog/bindings/text.lm2#L7053):**

  ```lm2
  text\ryu\f2s(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_21c07d03e1e746aa).

- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7155)

  **Форма вызова [`f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7155):**

  ```lm2
  text\ryu\f2s_buffered(input_f input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_8caf7ed9e43a3908).

- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7145)

  **Форма вызова [`f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7145):**

  ```lm2
  text\ryu\f2s_buffered_n(input_f input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_f03718d55ca214de).

<a id="example-capi_03546f11cfae0158"></a>
#### Шаблон вызова: `text\d2s_buffered_n`

Запись double со значением 1 в кратчайшем экспоненциальном формате с точным обратным преобразованием.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        double: f
        @char: result
        return: int
        run:
            return: text\d2s_buffered_n(f result)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `f` | `1.0` — An exactly representable double value. |
| `result` | A writable native char buffer with at least 25 bytes of capacity. |

Проверка ожидает нативный результат: `3`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| The first three bytes are ASCII 1E0; no terminator is promised by d2s_buffered_n. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[49, 69, 48]` |

[Пример LMX](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L55) · [Проверка LMX](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L75)

Статус исполнения проверок: `NOT_RUN`.

### Форматирование в буфер или новую строку

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `text` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | Шаблон и значения форматирования либо число с основанием radix. Buf получает текст, strp — выделенную строку; callback/flush_func получает порции вывода и пользовательское состояние. |

- [`text\asprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ce7cb7384a3cb7)

  Это работает точно так же, как asprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte во вновь выделенной string, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_asprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [SDL_stdinc.h:4236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4236) · [SDL_stdinc.h:4263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49ce7cb7384a3cb7).

- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L7682)

  Преобразовать integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_itoa`](../../docs/core_catalog/bindings/text.lm2#L7682):**

  ```lm2
  text\sdl\itoa(input_value input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3454) · [SDL_stdinc.h:3480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f0bee43c199ca5f).

- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L7427)

  Преобразуйте длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_lltoa`](../../docs/core_catalog/bindings/text.lm2#L7427):**

  ```lm2
  text\sdl\lltoa(input_value input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3568) · [SDL_stdinc.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94acb0d997a0e048).

- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L7666)

  Преобразуйте длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ltoa`](../../docs/core_catalog/bindings/text.lm2#L7666):**

  ```lm2
  text\sdl\ltoa(input_value input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3510) · [SDL_stdinc.h:3536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87ab87e440bb8324).

- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d)

  Это работает точно так же, как snprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte, которые необходимо записать, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  Источник: [SDL_stdinc.h:4128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4128) · [SDL_stdinc.h:4159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbb01960bda9cd5d).

- [`text\swprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683)

  Это работает точно так же, как swprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество широких символов, которые следует записать, не считая null terminator-терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_swprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  Источник: [SDL_stdinc.h:4161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4161) · [SDL_stdinc.h:4193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d68fdac874a7683).

- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L7731)

  Преобразуйте integer без знака в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_uitoa`](../../docs/core_catalog/bindings/text.lm2#L7731):**

  ```lm2
  text\sdl\uitoa(input_value input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3482) · [SDL_stdinc.h:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a733801d82d10395).

- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L7650)

  Преобразуйте unsigned длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ulltoa`](../../docs/core_catalog/bindings/text.lm2#L7650):**

  ```lm2
  text\sdl\ulltoa(input_value input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3596) · [SDL_stdinc.h:3622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932f2d84567e4f19).

- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L7634)

  Преобразуйте unsigned длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ultoa`](../../docs/core_catalog/bindings/text.lm2#L7634):**

  ```lm2
  text\sdl\ultoa(input_value input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:3538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3538) · [SDL_stdinc.h:3564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b6256644deb7a31).

- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L7715)

  Это работает точно так же, как vasprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte во вновь выделенной string, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова [`SDL_vasprintf`](../../docs/core_catalog/bindings/text.lm2#L7715):**

  ```lm2
  text\sdl\vasprintf(input_strp input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4265) · [SDL_stdinc.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d283a1daa3984a0).

- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903)

  Это работает точно так же, как vsnprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte, которые необходимо записать, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_vsnprintf`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  Источник: [SDL_string.c:2131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L2131) · [SDL_stdinc.h:4195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_184828ed6e1aa903).

- [`text\vswprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab)

  Это работает точно так же, как vswprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество широких символов, которые следует записать, не считая null terminator-терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_vswprintf`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  Источник: [SDL_stdinc.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4215) · [SDL_stdinc.h:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5ad8b140ee8bfab).

- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L771)

  создать строковое представление int, выделенное из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_itoa`](../../docs/core_catalog/bindings/text.lm2#L771):**

  ```lm2
  text\apr\itoa(input_p input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L295) · [apr_strings.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_169b2b30c2c15c0e).

- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L757)

  создать строковое представление длинного объекта, выделенного из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_ltoa`](../../docs/core_catalog/bindings/text.lm2#L757):**

  ```lm2
  text\apr\ltoa(input_p input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L303) · [apr_strings.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ba5a73ada0e04b16).

- [`text\psprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d)

  Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула... argument, используемые при печати данных

  **Результат:** Новая string

  **Форма вызова `apr_psprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [apr_strings.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L174) · [apr_strings.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b95e6bb5770b2c3d).

- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L578)

  Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула.

  **Результат:** Новая string

  **Форма вызова [`apr_pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L578):**

  ```lm2
  text\apr\pvsprintf(input_p input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L164) · [apr_strings.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b2950deafd0f3167).

- [`text\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119)

  Процедура snprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения. ... argument, используемые для заполнения string format.

  **Форма вызова `apr_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [apr_strings.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L271) · [apr_strings.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_991f4101bce15119).

- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L144)

  apr_vformatter() — это стандартная процедура форматирования в стиле printf с некоторыми расширениями.

  **Форма вызова [`apr_vformatter`](../../docs/core_catalog/bindings/text.lm2#L144):**

  ```lm2
  text\apr\vformatter(input_flush_func input_c input_fmt input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_lib.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L102) · [apr_lib.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c4088f2b6183da14).

- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L823)

  Процедура vsnprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения.

  **Форма вызова [`apr_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L823):**

  ```lm2
  text\apr\vsnprintf(input_buf input_len input_format input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strings.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L283) · [apr_strings.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_85f9c69ce458b4d0).

- [`text\bprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15)

  **Форма вызова `gb_bprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a4bd26179e4e6f15).

- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3244)

  **Форма вызова [`gb_bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3244):**

  ```lm2
  text\gb\bprintf_va(input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_184b8d38dc4d0146).

- [`text\fprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726)

  **Форма вызова `gb_fprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7948c4b2f5180726).

- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3309)

  **Форма вызова [`gb_fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3309):**

  ```lm2
  text\gb\fprintf_va(input_f input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8e819d5b3dbe4a5).

- [`text\printf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87)

  /////////////////////////////////////////////////////////////

  **Форма вызова `gb_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe8b9f640540bb87).

- [`text\printf_err`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d)

  **Форма вызова `gb_printf_err`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fb6e0e7cad74521d).

- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3227)

  **Форма вызова [`gb_printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3227):**

  ```lm2
  text\gb\printf_err_va(input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7b0847eb18b859d).

- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L3233)

  **Форма вызова [`gb_printf_va`](../../docs/core_catalog/bindings/text.lm2#L3233):**

  ```lm2
  text\gb\printf_va(input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fead2e0709cc710a).

- [`text\gb\snprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca)

  **Форма вызова `gb_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_74ffa131aa7d55ca).

- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3344)

  **Форма вызова [`gb_snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3344):**

  ```lm2
  text\gb\snprintf_va(input_str input_n input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dcc9df44a241286a).

- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L8245)

  **Форма вызова [`stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L8245):**

  ```lm2
  text\stb\stbsp_set_separators(input_comma input_period)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c2548970fa8dcf88).

- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b)

  **Форма вызова `stbsp_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_756a3c9aeecce38b).

- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111)

  **Форма вызова `stbsp_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_92920780d2264111).

- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L8293)

  **Форма вызова [`stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L8293):**

  ```lm2
  text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4f546e3a07ae66df).

- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L8277)

  **Форма вызова [`stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L8277):**

  ```lm2
  text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_559c22560b0d2966).

- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L8263)

  **Форма вызова [`stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L8263):**

  ```lm2
  text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c77a61bc6bff860e).

<a id="purpose-encoding"></a>
## Кодировки и Unicode

UTF-8 представляет кодовую точку одним или несколькими байтами. Функции обхода, длины и копирования различают эти единицы; перед изменением строки проверяют доступную ёмкость в байтах.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8, кодовая точка или строка назначения. Out_codepoint принимает декодированный символ, replacement задаёт символ/строку замены. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3117)

  **Форма вызова [`gb_string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3117):**

  ```lm2
  text\gb\string_append_rune(input_str input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0b53356c53fb5f1f).

- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L10209)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра.

  **Форма вызова [`utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L10209):**

  ```lm2
  text\utf8\utf8casecmp(input_src1 input_src2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:133](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L133) · [utf8.h:136](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_e6711380456bad58).

- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L10190)

  Положение иглы string utf8 в стоге сена string utf8, без учета регистра.

  **Форма вызова [`utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L10190):**

  ```lm2
  text\utf8\utf8casestr(input_haystack input_needle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:238](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L238) · [utf8.h:241](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_232a6c001a15f2c5).

- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L10560)

  Добавьте string utf8 src к string utf8 dst.

  **Форма вызова [`utf8cat`](../../docs/core_catalog/bindings/text.lm2#L10560):**

  ```lm2
  text\utf8\utf8cat(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:138](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L138) · [utf8.h:140](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_2906612735113e7f).

- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10598)

  Запишите кодовую точку в данную string и верните адрес в следующее место после записанной кодовой точки. Передайте количество byte, оставшихся в buffer, в n. Если для кодовой точки недостаточно места, эта function возвращает значение null.

  **Форма вызова [`utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10598):**

  ```lm2
  text\utf8\utf8catcodepoint(input_str input_chr input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:270](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L270) · [utf8.h:275](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_4a78281581f3d204).

- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L10422)

  Найдите первое совпадение кодовой точки utf8 chr в string utf8 src.

  **Форма вызова [`utf8chr`](../../docs/core_catalog/bindings/text.lm2#L10422):**

  ```lm2
  text\utf8\utf8chr(input_src input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:142](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L142) · [utf8.h:144](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_886733e3c7c58baf).

- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L10216)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно.

  **Форма вызова [`utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L10216):**

  ```lm2
  text\utf8\utf8cmp(input_src1 input_src2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:146](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L146) · [utf8.h:148](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_35d7f1dc07c470be).

- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L10513)

  Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес следующего кодового знака utf8 после текущего в str.

  **Форма вызова [`utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L10513):**

  ```lm2
  text\utf8\utf8codepoint(input_str input_out_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:257](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L257) · [utf8.h:260](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_39a4a737ac469144).

- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L10276)

  Вычисляет размер следующего кода utf8 в str.

  **Форма вызова [`utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L10276):**

  ```lm2
  text\utf8\utf8codepointcalcsize(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:263](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L263) · [utf8.h:265](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_ccb68f0c180bb2ef).

- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L10352)

  Возвращает размер заданной кодовой точки в byte.

  **Форма вызова [`utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L10352):**

  ```lm2
  text\utf8\utf8codepointsize(input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:267](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L267) · [utf8.h:268](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_53f1a42c1a9d876a).

- [`text\utf8coll`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e)

  **Форма вызова `utf8coll`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [utf8.h:429](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_54e0658770c43c1e).

- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L10567)

  Скопируйте string utf8 src в memory, выделенную в dst.

  **Форма вызова [`utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L10567):**

  ```lm2
  text\utf8\utf8cpy(input_dst input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:151](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L151) · [utf8.h:153](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_fac68830b9d34f04).

- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L10242)

  Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8, а не из отклоненной string utf8.

  **Форма вызова [`utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L10242):**

  ```lm2
  text\utf8\utf8cspn(input_src input_reject)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:155](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L155) · [utf8.h:158](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_635fb3bca4c57100).

- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L10253)

  Дублируйте string utf8 src, получив ее размер, выделив новый buffer, скопировав данные, и вернув его. Или 0, если malloc не удалось.

  **Форма вызова [`utf8dup`](../../docs/core_catalog/bindings/text.lm2#L10253):**

  ```lm2
  text\utf8\utf8dup(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:160](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L160) · [utf8.h:162](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_02dc4a6cd8914159).

- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L10384)

  Дублируйте string utf8 src, получив ее размер, вызвав alloc_func_ptr для копирования данных в новый buffer и вернув его. Или 0, если alloc_func_ptr вернул ноль.

  **Форма вызова [`utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L10384):**

  ```lm2
  text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:301](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L301) · [utf8.h:304](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_bf9266591a899e9c).

- [`text\utf8fry`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f)

  **Форма вызова `utf8fry`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [utf8.h:540](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_dc43988428ce0c5f).

- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L10336)

  Возвращает 1, если заданный символ в нижнем регистре, или 0, если это не так.

  **Форма вызова [`utf8islower`](../../docs/core_catalog/bindings/text.lm2#L10336):**

  ```lm2
  text\utf8\utf8islower(input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:277](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L277) · [utf8.h:278](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6cdf68dd97272057).

- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L10342)

  Возвращает 1, если заданный символ в верхнем регистре, или 0, если это не так.

  **Форма вызова [`utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L10342):**

  ```lm2
  text\utf8\utf8isupper(input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:280](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L280) · [utf8.h:281](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_b5e22c2dc6c171c2).

- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L10286)

  Количество кодовых точек utf8 в string utf8 str, исключая нулевой завершающий byte.

  **Форма вызова [`utf8len`](../../docs/core_catalog/bindings/text.lm2#L10286):**

  ```lm2
  text\utf8\utf8len(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:164](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L164) · [utf8.h:166](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_4fda53d8fdb7c33c).

- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L10319)

  Преобразуйте данную string во все кодовые точки нижнего регистра.

  **Форма вызова [`utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L10319):**

  ```lm2
  text\utf8\utf8lwr(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:283](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L283) · [utf8.h:284](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_0e0831e3724ca341).

- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10362)

  Если возможно, используйте строчные буквы кода.

  **Форма вызова [`utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10362):**

  ```lm2
  text\utf8\utf8lwrcodepoint(input_cp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:289](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L289) · [utf8.h:290](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_e81d3fcc84c908a8).

- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L10581)

  Учитывая string с нулевым завершением, делает string допустимой, заменяя недопустимые кодовые точки заменой 1-byte. В случае успеха возвращает 0.

  **Форма вызова [`utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L10581):**

  ```lm2
  text\utf8\utf8makevalid(input_str input_replacement)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:252](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L252) · [utf8.h:254](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_972e0758a5a5fff8).

- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L10400)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра. Проверка не более n byte каждой string utf8.

  **Форма вызова [`utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L10400):**

  ```lm2
  text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:172](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L172) · [utf8.h:176](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_d41ec3b26ed672ad).

- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L10537)

  Добавьте string utf8 src к string utf8 dst, записав не более n+1 byte. Может создать недопустимую string utf8, если n находится на середине кодовой точки utf8.

  **Форма вызова [`utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L10537):**

  ```lm2
  text\utf8\utf8ncat(input_dst input_src input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:178](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L178) · [utf8.h:182](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_9ffd9125ac9cdca7).

- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L10409)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно. Проверка не более n byte каждой string utf8.

  **Форма вызова [`utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L10409):**

  ```lm2
  text\utf8\utf8ncmp(input_src1 input_src2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:185](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L185) · [utf8.h:189](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_cde14fea8273125d).

- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L10547)

  Скопируйте string utf8 src в memory, выделенную в dst. Копирует не более n byte. Если n попадает в кодовую точку utf8 или если в dst недостаточно места для нулевого терминатора, последняя string будет обрезана, чтобы сохранить валидность utf8.

  **Форма вызова [`utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L10547):**

  ```lm2
  text\utf8\utf8ncpy(input_dst input_src input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:191](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L191) · [utf8.h:198](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_aec90389b03506c1).

- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L10449)

  Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

  **Форма вызова [`utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L10449):**

  ```lm2
  text\utf8\utf8ndup(input_src input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:201](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L201) · [utf8.h:205](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6b3da43c17b9d43c).

- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L10499)

  Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

  **Форма вызова [`utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L10499):**

  ```lm2
  text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:309](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L309) · [utf8.h:313](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_f049d65b26e393db).

- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L10461)

  Аналогично utf8len, за исключением того, что просматривается не более n byte src.

  **Форма вызова [`utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L10461):**

  ```lm2
  text\utf8\utf8nlen(input_str input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:168](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L168) · [utf8.h:169](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_c987edc43b55b993).

- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L10469)

  Аналогично utf8size, за исключением того, что просматривается не более n byte src и исключается нулевой завершающий byte.

  **Форма вызова [`utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L10469):**

  ```lm2
  text\utf8\utf8nsize_lazy(input_str input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:224](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L224) · [utf8.h:227](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_b5f9fa92914e7c0e).

- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L10481)

  Аналогично utf8valid, за исключением того, что просматривается не более n byte src.

  **Форма вызова [`utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L10481):**

  ```lm2
  text\utf8\utf8nvalid(input_str input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:248](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L248) · [utf8.h:250](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_1b75e8745ea98eec).

- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L10266)

  Находит в utf8 string str первое вхождение любого byte из utf8 string accept, либо возвращает 0, если совпадений нет.

  **Форма вызова [`utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L10266):**

  ```lm2
  text\utf8\utf8pbrk(input_str input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:207](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L207) · [utf8.h:210](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6d5a7259e943a550).

- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L10435)

  Найдите последнее совпадение кодовой точки utf8 chr в string utf8 src.

  **Форма вызова [`utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L10435):**

  ```lm2
  text\utf8\utf8rchr(input_src input_chr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:212](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L212) · [utf8.h:214](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_8fd7400b89d99c6b).

- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10521)

  Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес предыдущего кодового знака utf8 перед текущим в str.

  **Форма вызова [`utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10521):**

  ```lm2
  text\utf8\utf8rcodepoint(input_str input_out_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:295](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L295) · [utf8.h:298](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_7f0cca0d23648775).

- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L10292)

  Количество byte в string utf8 str, включая нулевой завершающий byte.

  **Форма вызова [`utf8size`](../../docs/core_catalog/bindings/text.lm2#L10292):**

  ```lm2
  text\utf8\utf8size(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:216](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L216) · [utf8.h:218](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_c88f69cfeff3c4d1).

- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L10298)

  Аналогично utf8size, за исключением того, что нулевой завершающий byte исключается.

  **Форма вызова [`utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L10298):**

  ```lm2
  text\utf8\utf8size_lazy(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:220](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L220) · [utf8.h:222](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_1cdde520273e7e30).

- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L10229)

  Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8 из string utf8 Accept.

  **Форма вызова [`utf8spn`](../../docs/core_catalog/bindings/text.lm2#L10229):**

  ```lm2
  text\utf8\utf8spn(input_src input_accept)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:229](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L229) · [utf8.h:232](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_2ac0db37a43cd112).

- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L10197)

  Положение иглы string utf8 в стоге сена string utf8.

  **Форма вызова [`utf8str`](../../docs/core_catalog/bindings/text.lm2#L10197):**

  ```lm2
  text\utf8\utf8str(input_haystack input_needle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:234](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L234) · [utf8.h:236](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_f4cc4fb5c2d48869).

- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L10325)

  Преобразуйте данную string во все кодовые точки в верхнем регистре.

  **Форма вызова [`utf8upr`](../../docs/core_catalog/bindings/text.lm2#L10325):**

  ```lm2
  text\utf8\utf8upr(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:286](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L286) · [utf8.h:287](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_7e21b60a12aeec03).

- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10368)

  Если возможно, используйте верхний регистр кода.

  **Форма вызова [`utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10368):**

  ```lm2
  text\utf8\utf8uprcodepoint(input_cp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:292](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L292) · [utf8.h:293](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6a51423fc7c61027).

- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L10308)

  Возвращайте 0 в случае успеха или позицию недопустимого кода utf8 в случае неудачи.

  **Форма вызова [`utf8valid`](../../docs/core_catalog/bindings/text.lm2#L10308):**

  ```lm2
  text\utf8\utf8valid(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utf8.h:243](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L243) · [utf8.h:246](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_35a450c3f204b811).

<a id="example-capi_53f1a42c1a9d876a"></a>
### Шаблон вызова: `text\utf8codepointsize`

Расчёт трёхбайтовой ширины UTF-8 для U+20AC, знака евро.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.utf8_int32_t: chr
        return: size_t
        run:
            return: text\utf8codepointsize(chr)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `chr` | `8364` — A valid Unicode scalar value U+20AC. |

Условия этого примера:

- Supply a valid scalar value. This width helper is not a standalone validator for negative values, surrogates or values beyond Unicode's maximum.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.
