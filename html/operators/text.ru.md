# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9487) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L1358) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L3224) | Память, строки, контейнеры, файлы и системные службы. |
| Ryū | [Справка](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L8126) | Кратчайшая запись числа с плавающей точкой, восстанавливающая исходное значение, а также фиксированный и экспоненциальный форматы. |
| tiny-regex-c | [Справка](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9565) | Сопоставление компактного подмножества регулярных выражений с возвратом позиции и длины совпадения. |
| LibWapcaplet | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L3891) | Интернирование строк байтов в общей таблице со счётчиками ссылок: одинаковые строки используют одну запись. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L17) | Строки в пулах памяти, экранирование, разбиение и форматирование. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L8270) | Переносимые строковые функции, форматирование и преобразование UTF-8. |
| utf8.h | [Справка](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L11740) | Операции строк UTF-8 учитывают кодовую точку и число байтов её кодирования как отдельные величины. |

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

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8562)

  Получите строковое представление ASCII для данного SDL_GUID.

  **Форма вызова [`SDL_GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8562):**

  ```lm2
  text\sdl\GUIDToString(input_guid input_pszGUID input_cbGUID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать руководство в печатную string

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StringToGUID

  </details>

  **Реализация C:** [SDL_guid.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=ru#line-24)

  Источник: [SDL_guid.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L23) · [SDL_guid.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64fb8c7491bb3890).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GUIDToString](https://wiki.libsdl.org/SDL3/SDL_GUIDToString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8921)

  Сообщите предпочтительный языковой стандарт пользователя.

  **Результат:** завершенный array pointer локали NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8921):**

  ```lm2
  text\sdl\GetPreferredLocales(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемые string языка имеют format xx, где 'xx' — это спецификатор языка ISO-639
   (например, "en" для английского языка, "de" для немецкого языка и т. д.).
  string страны имеют format YY, где "YY" — это код страны ISO-3166  (например, "US" для США, "CA" для Канады и т. д.). Страна может быть NULL, если для них нет конкретных указаний (поэтому вы можете получить { "en", "US" } для американского английского, но { "en", NULL } означает «английский язык в общем»). Языковые string никогда не являются NULL, за исключением завершения array.

  Обратите внимание, что не все эти string являются символами 2; некоторые из них три и более.

  Возвращаемый список локалей находится в порядке предпочтений пользователя. Например, гражданин Германии, свободно владеющий английским языком US и знающий японский язык в достаточной степени, чтобы ориентироваться в Токио, может иметь такой список: { "de", "en_US",
  "jp", NULL }. Кто-то из Англии может предпочесть британский английский (где "color" пишется как "colour" и т. д.), но согласится на что-нибудь вроде этого: { "en_GB", "en", NULL }.

  Эта function возвращает NULL в случае ошибки, в том числе когда платформа вообще не предоставляет эту информацию.

  Это может быть вызов "slow", который должен запросить операционную систему. Лучше всего запросить это один раз и сохранить результаты. Однако этот список может измениться, обычно потому, что пользователь изменил системные настройки за пределами вашей программы; В этом случае SDL отправит событие SDL_EVENT_LOCALE_CHANGED, если это возможно, и вы можете вызвать эту function еще раз, чтобы получить обновленную копию предпочтительных локалей.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_locale.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Flocale%2FSDL_locale.c&lang=ru#line-101)

  Источник: [SDL_locale.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L66) · [SDL_locale.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ce9f47b67ae0fb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPreferredLocales](https://wiki.libsdl.org/SDL3/SDL_GetPreferredLocales) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8361)

  Преобразуйте string GUID в structure SDL_GUID.

  **Результат:** structure SDL_GUID.

  **Форма вызова [`SDL_StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8361):**

  ```lm2
  text\sdl\StringToGUID(input_pchGUID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не выполняет проверку ошибок. Если этой function будет передана string, содержащая недопустимый GUID, function выполнится автоматически, но сгенерированный GUID не будет полезен.

  преобразовать строковую версию руководства в структуру

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GUIDToString

  </details>

  **Реализация C:** [SDL_guid.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=ru#line-69)

  Источник: [SDL_guid.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L68) · [SDL_guid.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9f475d96619e219).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StringToGUID](https://wiki.libsdl.org/SDL3/SDL_StringToGUID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L8445)

  Это работает точно так же, как strlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в byte, исключая нулевой терминатор) `src`.

  **Форма вызова [`SDL_strlen`](../../docs/core_catalog/bindings/text.lm2#L8445):**

  ```lm2
  text\sdl\strlen(input_str)
  ```

  <a id="worked-capi_5e6e3e983070e685"></a>
  **Пример на LMX · `SDL_strlen`**

  Измерим строку C LMX перед копированием. Для завершающего нуля нужно выделить ещё один байт.

  ```lm2
  TitleStorage:
      const_char_ptr: title
      return: size_t
      run:
          size_t: length text\sdl\strlen(title)
          return: length + 1
  ```

  Длина текста 3 байта, размер буфера 4 байта.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подсчитывает byte в `str`, исключая нулевой терминатор.

  Если вам нужна длина string UTF-8 , рассмотрите возможность использования SDL_utf8strlen().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strnlen
  са: SDL_utf8strlen
  са: SDL_utf8strnlen

  </details>

  **Реализация C:** [SDL_string.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-724)

  Источник: [SDL_stdinc.h:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3019) · [SDL_stdinc.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3037)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e6e3e983070e685).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strlen](https://wiki.libsdl.org/SDL3/SDL_strlen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L8894)

  Преобразовать string в нижний регистр.

  **Результат:** в эту function передан pointer `str`.

  **Форма вызова [`SDL_strlwr`](../../docs/core_catalog/bindings/text.lm2#L8894):**

  ```lm2
  text\sdl\strlwr(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'A' до 'Z' в нижний регистр.

  Эта function работает с string byte с нулевым завершением - даже если она имеет неверный формат UTF-8! - и преобразует символы ASCII от 'A' до 'Z' в их эквиваленты в нижнем регистре на месте, возвращая исходный pointer `str`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strupr

  </details>

  **Реализация C:** [SDL_string.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1057)

  Источник: [SDL_stdinc.h:3233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3233) · [SDL_stdinc.h:3252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ef971e09b8ea2b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strlwr](https://wiki.libsdl.org/SDL3/SDL_strlwr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L8753)

  Это работает точно так же, как strnlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в byte, исключая нулевой терминатор) `src`, но не более `maxlen`.

  **Форма вызова [`SDL_strnlen`](../../docs/core_catalog/bindings/text.lm2#L8753):**

  ```lm2
  text\sdl\strnlen(input_str input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считает максимум до `maxlen` byte в `str`, исключая нулевой терминатор.

  Если вам нужна длина string UTF-8 , рассмотрите возможность использования SDL_utf8strnlen().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlen
  са: SDL_utf8strlen
  са: SDL_utf8strnlen

  </details>

  **Реализация C:** [SDL_string.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-737)

  Источник: [SDL_stdinc.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3039) · [SDL_stdinc.h:3061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ba9a6cc0aff561f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strnlen](https://wiki.libsdl.org/SDL3/SDL_strnlen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L8578)

  Найдите в string длиной до n byte первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strnstr`](../../docs/core_catalog/bindings/text.lm2#L8578):**

  ```lm2
  text\sdl\strnstr(input_haystack input_needle input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдена запрошенная подстрока или null terminator-терминатор, завершающий string, или будут проверены byte `maxlen`. Эту function можно использовать для string без нулевого терминатора.

  Обратите внимание, что при этом ищутся string _bytes_, а не _characters_, поэтому поиск неверных и неполных последовательностей UTF-8  разрешен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1105)

  Источник: [SDL_stdinc.h:3313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3313) · [SDL_stdinc.h:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87cd76834fe8600b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strnstr](https://wiki.libsdl.org/SDL3/SDL_strnstr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8401)

  Ищет в string первое вхождение любого символа, содержащегося в наборе разрывов, и возвращает pointer из string на этот символ.

  **Результат:** pointer на местоположение в строке первого появления символа, присутствующего в наборе разрывов, или NULL, если он не найден.

  **Форма вызова [`SDL_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8401):**

  ```lm2
  text\sdl\strpbrk(input_str input_breakset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2479)

  Источник: [SDL_stdinc.h:3954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3954) · [SDL_stdinc.h:3970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8af9146a5dc659b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strpbrk](https://wiki.libsdl.org/SDL3/SDL_strpbrk) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L8901)

  Перевернуть содержимое string.

  **Результат:** `str`.

  **Форма вызова [`SDL_strrev`](../../docs/core_catalog/bindings/text.lm2#L8901):**

  ```lm2
  text\sdl\strrev(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это переворачивает string с нулевым завершением на месте. Меняется только содержимое string; null terminator-терминатор остается в конце перевернутой string.

  **предупреждение**: эта function меняет местами _bytes_ string, а не кодовые точки. Если `str` представляет собой string UTF-8  с кодовыми точками Unicode > 127, это приведет к порче строковых данных. Эту function следует использовать только для string, полностью состоящих из младших символов ASCII.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1029)

  Источник: [SDL_stdinc.h:3191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3191) · [SDL_stdinc.h:3210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02806256cc84c5fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strrev](https://wiki.libsdl.org/SDL3/SDL_strrev) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L8908)

  Преобразовать string в верхний регистр.

  **Результат:** в эту function передан pointer `str`.

  **Форма вызова [`SDL_strupr`](../../docs/core_catalog/bindings/text.lm2#L8908):**

  ```lm2
  text\sdl\strupr(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'A' до 'Z' в верхний регистр.

  Эта function работает с string byte с нулевым завершением - даже если она имеет неверный формат UTF-8! - и преобразует символы ASCII от 'a' до 'z' в их эквиваленты в верхнем регистре на месте, возвращая исходный pointer `str`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlwr

  </details>

  **Реализация C:** [SDL_string.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1047)

  Источник: [SDL_stdinc.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3212) · [SDL_stdinc.h:3231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbb5fa5fe0f3a90b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strupr](https://wiki.libsdl.org/SDL3/SDL_strupr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L1231)

  Разберите string C `str` на unsigned битовое число 32 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L1231):**

  ```lm2
  text\apr\cstr_atoui(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoui64(), включая верхний предел APR_INT64_MAX.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-345)

  Источник: [apr_cstr.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L264) · [apr_cstr.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_11cb29a87809e0b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L910)

  Разберите string C `str` на unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L910):**

  ```lm2
  text\apr\cstr_atoui64(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoui64(), включая верхний предел APR_INT64_MAX.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-340)

  Источник: [apr_cstr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L252) · [apr_cstr.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ccf274db4b6e1781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L191)

  Возвращает количество разрывов строк в `msg`, допуская любой вид завершения новой строки (CR, LF, CRLF,  или LFCR), даже несовместимый.

  **Форма вызова [`apr_cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L191):**

  ```lm2
  text\apr\cstr_count_newlines(input_msg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-150)

  Источник: [apr_cstr.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L127) · [apr_cstr.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce193ffa5ddc0802).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L240)

  Пропустите общий префикс `prefix` из string C `str` и верните pointer на следующий символ после префикса. Верните `NULL`, если `str` не начинается с `prefix.`.

  **Форма вызова [`apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L240):**

  ```lm2
  text\apr\cstr_skip_prefix(input_str input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-390)

  Источник: [apr_cstr.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L276) · [apr_cstr.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_75435625dd422052).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L202)

  вернуть последний элемент пути

  **Результат:** последний элемент пути

  **Форма вызова [`apr_filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L202):**

  ```lm2
  text\apr\filepath_name_get(input_pathname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например:
  "/foo/bar/gum"    -> "gum"
  "/foo/bar/gum/"   -> ""
  "gum"             -> "gum"
  "bs\\path\\stuff" -> "stuff"

  </details>

  **Реализация C:** [apr_cpystrn.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-198)

  Источник: [apr_lib.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L71) · [apr_lib.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f37ebe768a936a24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L599)

  создать строковое представление apr_off_t, выделенное из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L599):**

  ```lm2
  text\apr\off_t_toa(input_p input_n)
  ```

  **Реализация C:** [apr_strings.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-408)

  Источник: [apr_strings.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L311) · [apr_strings.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2ef87a3e55c4c66f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L266)

  Отформатируйте двоичный размер (величины 2^10, а не 10^3) из apr_off_t, как byte, K, M, T и т. д., в четырехсимвольную сжатую удобочитаемую string. Обо всех отрицательных размерах сообщается '-', apr_strfsize форматирует только положительные значения.

  **Результат:** Буф передан в apr_strfsize().

  **Форма вызова [`apr_strfsize`](../../docs/core_catalog/bindings/text.lm2#L266):**

  ```lm2
  text\apr\strfsize(input_size input_buf)
  ```

  **Реализация C:** [apr_strings.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-432)

  Источник: [apr_strings.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L364) · [apr_strings.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_179fb7f14ebef23d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3265)

  **Форма вызова [`gb_str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3265):**

  ```lm2
  text\gb\str_has_prefix(input_str input_prefix)
  ```

  **Реализация в заголовке:** [gb.h:6239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6239)

  Источник: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_57ec3afb230fcc1a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_has_prefix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3276)

  **Форма вызова [`gb_str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3276):**

  ```lm2
  text\gb\str_has_suffix(input_str input_suffix)
  ```

  **Реализация в заголовке:** [gb.h:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6248)

  Источник: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8dba916a44c03beb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_has_suffix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3472)

  **Форма вызова [`gb_str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3472):**

  ```lm2
  text\gb\str_to_f32(input_str input_end_ptr)
  ```

  **Реализация в заголовке:** [gb.h:6445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6445)

  Источник: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e0a79d9ca70bd0e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_f32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3483)

  **Форма вызова [`gb_str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3483):**

  ```lm2
  text\gb\str_to_f64(input_str input_end_ptr)
  ```

  **Реализация в заголовке:** [gb.h:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6451)

  Источник: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_18c392bb3b23d5f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3497)

  **Форма вызова [`gb_str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3497):**

  ```lm2
  text\gb\str_to_i64(input_str input_end_ptr input_base)
  ```

  **Реализация в заголовке:** [gb.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6379)

  Источник: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_09c2eeffd17a9b50).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3511)

  Сделать лучше

  **Форма вызова [`gb_str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3511):**

  ```lm2
  text\gb\str_to_u64(input_str input_end_ptr input_base)
  ```

  **Реализация в заголовке:** [gb.h:6362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6362)

  Источник: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_33bbfba2dc5ca20f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3399)

  **Форма вызова [`gb_string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3399):**

  ```lm2
  text\gb\string_capacity(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6581)

  Источник: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b8862383050ce3d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_capacity](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L3353)

  **Форма вызова [`gb_string_clear`](../../docs/core_catalog/bindings/text.lm2#L3353):**

  ```lm2
  text\gb\string_clear(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6592)

  Источник: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e81e03c7f682a3b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_clear](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L3358)

  **Форма вызова [`gb_string_free`](../../docs/core_catalog/bindings/text.lm2#L3358):**

  ```lm2
  text\gb\string_free(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6570)

  Источник: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c8e3e369da87deb5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L3404)

  **Форма вызова [`gb_string_length`](../../docs/core_catalog/bindings/text.lm2#L3404):**

  ```lm2
  text\gb\string_length(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6580)

  Источник: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cf1b3d794194c742).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L3552)

  **Форма вызова [`gb_string_make`](../../docs/core_catalog/bindings/text.lm2#L3552):**

  ```lm2
  text\gb\string_make(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:6542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6542)

  Источник: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_49cac947d39ce7ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

  <a id="scenario-more_systems_gb_string_growth"></a>
  **Нарастить строку с принадлежащей ей памятью**

  Создадим строку «Moon» распределителем памяти gb и допишем « base». При увеличении строка может переместиться, поэтому сохраним возвращённый адрес.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsGbStringGrowth:
      return: int
      run:
          text\gb\gbString: caption text\gb\string_make(os\memory\gb\heap_allocator() "Moon")
          Standard\assert(caption != 0)
          caption := text\gb\string_appendc(caption " base")
          Standard\assert(caption != 0 && text\gb\string_length(caption) = 9)
          Standard\assert(Standard\strcmp(caption "Moon base") = 0)
          text\gb\string_free(caption)
          Standard\puts("gb string = Moon base; length = 9")
          return: 0
  ```

  Результат — «Moon base» длиной 9 байтов. Освободим строку функцией gb_string_free, которая использует сохранённый распределитель.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.lm3&lang=ru&ref=main#line-1)

- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3566)

  **Форма вызова [`gb_string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3566):**

  ```lm2
  text\gb\string_make_length(input_a input_str input_num_bytes)
  ```

  **Реализация в заголовке:** [gb.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6547)

  Источник: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d98125c1d20d1e5a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3590)

  **Форма вызова [`gb_string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3590):**

  ```lm2
  text\gb\string_make_reserve(input_a input_capacity)
  ```

  **Реализация в заголовке:** [gb.h:6521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6521)

  Источник: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a43dbb961e55faa3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make_reserve](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L3614)

  **Форма вызова [`gb_string_set`](../../docs/core_catalog/bindings/text.lm2#L3614):**

  ```lm2
  text\gb\string_set(input_str input_cstr)
  ```

  **Реализация в заголовке:** [gb.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6637)

  Источник: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d7619a4dec9efe60).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_set](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L3285)

  **Форма вызова [`gb_strlen`](../../docs/core_catalog/bindings/text.lm2#L3285):**

  ```lm2
  text\gb\strlen(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6085)

  Источник: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a6600473b2590246).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L3460)

  **Форма вызова [`gb_strnlen`](../../docs/core_catalog/bindings/text.lm2#L3460):**

  ```lm2
  text\gb\strnlen(input_str input_max_len)
  ```

  **Реализация в заголовке:** [gb.h:6107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6107)

  Источник: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ffb6610e92d49c9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L3786)

  **Форма вызова [`gb_strrev`](../../docs/core_catalog/bindings/text.lm2#L3786):**

  ```lm2
  text\gb\strrev(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6202)

  Источник: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ff9f806096e28d68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strrev](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1374)

  **Форма вызова [`lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1374):**

  ```lm2
  text\ea_libc\lmx_ea_strcoll(input_a input_b)
  ```

  **Реализация C:** [strcoll.c:3 (strcoll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcoll.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b424c41a817776bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1436)

  **Форма вызова [`lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1436):**

  ```lm2
  text\ea_libc\lmx_ea_strlen(input_s)
  ```

  **Реализация C:** [strlen.c:77 (strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrlen.c&lang=ru#line-77)

  Источник: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_0dafa6ac0fc5efb1).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1611)

  **Форма вызова [`lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1611):**

  ```lm2
  text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
  ```

  **Реализация C:** [strnlen.c:21 (strnlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnlen.c&lang=ru#line-21)

  Источник: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b65c4b69b25773d0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1548)

  **Форма вызова [`lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1548):**

  ```lm2
  text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
  ```

  **Реализация C:** [strnstr.c:48 (strnstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnstr.c&lang=ru#line-48)

  Источник: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b87fbb57672d5fc6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1385)

  **Форма вызова [`lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1385):**

  ```lm2
  text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
  ```

  **Реализация C:** [strpbrk.c:3 (strpbrk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrpbrk.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a052a2f5cfd18d9c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3945)

  Интернировать string.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3945):**

  ```lm2
  text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возьмите копию строковых данных, на которые ссылаются `s` и `slen`, и интернируйте их.  Полученный результат ::lwc_string можно использовать для простых и безрегистровых сравнений с помощью ::lwc_string_isequal и ::lwc_string_caseless_isequal соответственно.

  примечание: результат не ссылается на memory, на которую указывает `s`.
  Примечание. Если string уже присутствовала, ее reference count увеличивается, а не выделяется дополнительная memory.

  примечание: возвращаемая string в настоящее время завершается NULL, но это не обязательно будет иметь место в будущем.  Постарайтесь не полагаться на это.

  </details>

  **Реализация C:** [libwapcaplet.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-143)

  Источник: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6ed903f5d6d05d4f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_intern_string](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

  <a id="scenario-more_data_wapcaplet_intern"></a>
  **Сопоставить интернированные имена**

  Интернирование хранит одинаковые строки в общей записи. Получим два имени color и одно COLOR, затем сравним имена без учёта регистра.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libwapcaplet.lm2"

  WapcapletIntern:
      return: int
      run:
          @text\libwapcaplet\lwc_string: first
          @text\libwapcaplet\lwc_string: again
          @text\libwapcaplet\lwc_string: upper
          native_bool: equal false
          Standard\assert(text\lwc_intern_string("color", 5, @first) = WapcapletNative\lwc_error_ok())
          Standard\assert(text\lwc_intern_string("color", 5, @again) = WapcapletNative\lwc_error_ok())
          Standard\assert(text\lwc_intern_string("COLOR", 5, @upper) = WapcapletNative\lwc_error_ok())
          Standard\assert(first = again)
          Standard\assert(text\lwc_string_caseless_isequal(first, upper, @equal) = WapcapletNative\lwc_error_ok() && equal)
          WapcapletNative\unref(first)
          WapcapletNative\unref(again)
          WapcapletNative\unref(upper)
          Standard\puts("shared name: color; case-insensitive match")
          return: 0
  ```

  Одинаковые имена имеют один адрес, а сравнение с COLOR возвращает истину. Каждую полученную ссылку освобождаем; общая запись удаляется при последней ссылке.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.lm3&lang=ru&ref=main#line-1)

- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3957)

  Переберите context и верните каждую string в нем.

  **Форма вызова [`lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3957):**

  ```lm2
  text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в context не найдено ни одной string, то это имеет побочный эффект удаления глобального context, что уменьшит вероятность ложных срабатываний при проверке утечек.

  * Итерация ***

  </details>

  **Реализация C:** [libwapcaplet.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-270)

  Источник: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_e1a5f51567a009c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_iterate_strings](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)

- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L4040)

  Уничтожьте необработанный lwc_string.

  **Форма вызова [`lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L4040):**

  ```lm2
  text\libwapcaplet\lwc_string_destroy(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это уничтожает lwc_string, reference count которого указывает, что это должно быть так.

  </details>

  **Реализация C:** [libwapcaplet.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-187)

  Источник: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_5c3711198e4ab1eb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_destroy](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L4031)

  Увеличьте reference count на lwc_string.

  **Результат:** Строковый pointer, который будет использоваться в новой structure данных.

  **Пример из документации:**

  ```c
    myobject->str = lwc_string_ref(myparent->str);
  ```

  **Форма вызова [`lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L4031):**

  ```lm2
  text\libwapcaplet\lwc_string_ref(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это увеличивает количество ссылок на данную string. Вы должны использовать это при копировании pointer string в постоянную structure данных.

  Примечание. Используйте это, если копируете string и хотите, чтобы обе стороны сохранили право собственности.

  </details>

  **Реализация в заголовке:** [libwapcaplet.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140)

  Источник: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_2f48884dda930af0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_ref](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Пример на LMX · `lwc_intern_string`

Передадим три байта `LMX` и место под пустой указатель. Библиотека сохранит общее представление строки, чтобы одинаковые имена могли использовать его повторно.

```lm2
SharedName:
    const_char_ptr: letters
    @@text\libwapcaplet\lwc_string: result
    return: text\libwapcaplet\lwc_error
    run:
        size_t: length 3
        return: text\libwapcaplet\lwc_intern_string(letters length result)
```

Код 0 означает, что в `result` записана ссылка на строку. Верните её вызовом `lwc_string_unref`, когда имя больше не нужно.

[`lwc_intern_string`](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6ed903f5d6d05d4f) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L63) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L90)

**Практические примеры**

- [Сопоставить интернированные имена](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#scenario-more_data_wapcaplet_intern)

<a id="purpose-classification"></a>
## Классы символов и регистр

Предикаты определяют класс символа: цифра, буква, пробел или знак. Байтовые и Unicode-интерфейсы принимают разные единицы; преобразование регистра следует правилам выбранного семейства.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | Проверяемый символ или исходная/целевая строка при изменении регистра; hash/ret получает результат соответствующего строкового запроса. |

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L8457)

  Запрос, является ли символ буквенным (буквой) или цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isalnum`](../../docs/core_catalog/bindings/text.lm2#L8457):**

  ```lm2
  text\sdl\isalnum(input_x)
  ```

  <a id="worked-capi_a9bfb391305fb3ac"></a>
  **Пример на LMX · `SDL_isalnum`**

  Для цифры 7 передадим её код ASCII 55. Проверим, относится ли символ к буквам или цифрам.

  ```lm2
  WordCharacter:
      return: int
      run:
          int: code 55
          int: result text\sdl\isalnum(code)
          return: result != 0
  ```

  Для 7 проверка даёт истину. Пробел в эту группу не входит.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII для английского языка 'a-z', 'A-Z',  и «0-9».

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-512)

  Источник: [SDL_stdinc.h:2198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2198) · [SDL_stdinc.h:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9bfb391305fb3ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isalnum](https://wiki.libsdl.org/SDL3/SDL_isalnum) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L8464)

  Запрос, является ли символ буквенным (буквой).

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isalpha`](../../docs/core_catalog/bindings/text.lm2#L8464):**

  ```lm2
  text\sdl\isalpha(input_x)
  ```

  <a id="worked-capi_e645c52567fb6a75"></a>
  **Пример на LMX · `SDL_isalpha`**

  Допустимы только буквы. Проверим дефис с кодом 45.

  ```lm2
  LetterCheck:
      return: int
      run:
          int: ascii 45
          return: text\sdl\isalpha(ascii)
  ```

  Ответ равен нулю, поэтому дефис не подходит.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII для английского языка 'a-z' и 'A-Z'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-511)

  Источник: [SDL_stdinc.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2183) · [SDL_stdinc.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e645c52567fb6a75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isalpha](https://wiki.libsdl.org/SDL3/SDL_isalpha) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L8471)

  Сообщите, если символ пуст (пробел или табуляция).

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isblank`](../../docs/core_catalog/bindings/text.lm2#L8471):**

  ```lm2
  text\sdl\isblank(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII 0x20 (пробел) или 0x9 (табуляция).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-524)

  Источник: [SDL_stdinc.h:2213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2213) · [SDL_stdinc.h:2226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aefc4708b2ead90a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isblank](https://wiki.libsdl.org/SDL3/SDL_isblank) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8478)

  Сообщите, является ли персонаж управляющим персонажем.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8478):**

  ```lm2
  text\sdl\iscntrl(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 0 до 0x1F и 0x7F.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-521)

  Источник: [SDL_stdinc.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2228) · [SDL_stdinc.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3839f39892d142).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_iscntrl](https://wiki.libsdl.org/SDL3/SDL_iscntrl) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L8485)

  Сообщите, является ли символ числовой цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isdigit`](../../docs/core_catalog/bindings/text.lm2#L8485):**

  ```lm2
  text\sdl\isdigit(input_x)
  ```

  <a id="worked-capi_49ec1769a1b6a84b"></a>
  **Пример на LMX · `SDL_isdigit`**

  Получили байт 55. Проверим, обозначает ли он десятичную цифру.

  ```lm2
  DigitCheck:
      return: int
      run:
          int: ascii 55
          return: text\sdl\isdigit(ascii)
  ```

  Это код символа `7`. Результат ненулевой.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от '0' (0x30) до '9' (0x39).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-513)

  Источник: [SDL_stdinc.h:2243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2243) · [SDL_stdinc.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49ec1769a1b6a84b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isdigit](https://wiki.libsdl.org/SDL3/SDL_isdigit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L8492)

  Сообщает, является ли символ любым "printable", кроме пробела.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isgraph`](../../docs/core_catalog/bindings/text.lm2#L8492):**

  ```lm2
  text\sdl\isgraph(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имейте в виду, что "printable" имеет определение, которое восходит к текстовым терминалам с зарождения компьютеров, что делает эту function своего рода особым случаем, которая не подходит для управления текстом в Unicode (или для большинства других).

  **предупреждение**: независимо от языкового стандарта системы это эквивалентно `(SDL_isprint(x)) && ((x) != ' ')`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isprint

  </details>

  **Реализация C:** [SDL_stdlib.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-520)

  Источник: [SDL_stdinc.h:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2362) · [SDL_stdinc.h:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f69944795af7c45c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isgraph](https://wiki.libsdl.org/SDL3/SDL_isgraph) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L8499)

  Сообщить, если символ в нижнем регистре.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_islower`](../../docs/core_catalog/bindings/text.lm2#L8499):**

  ```lm2
  text\sdl\islower(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 'a' до 'z'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-518)

  Источник: [SDL_stdinc.h:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2328) · [SDL_stdinc.h:2341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2341)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dce6d7d93f491222).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_islower](https://wiki.libsdl.org/SDL3/SDL_islower) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L8506)

  Сообщите, если персонаж "printable".

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isprint`](../../docs/core_catalog/bindings/text.lm2#L8506):**

  ```lm2
  text\sdl\isprint(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имейте в виду, что "printable" имеет определение, которое восходит к текстовым терминалам с зарождения компьютеров, что делает эту function своего рода особым случаем, которая не подходит для управления текстом в Unicode (или для большинства других).

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от ' ' (0x20) до '~' (0x7E).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-519)

  Источник: [SDL_stdinc.h:2343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2343) · [SDL_stdinc.h:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fb2598ea2d618c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isprint](https://wiki.libsdl.org/SDL3/SDL_isprint) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L8513)

  Сообщить, является ли символ знаком препинания.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_ispunct`](../../docs/core_catalog/bindings/text.lm2#L8513):**

  ```lm2
  text\sdl\ispunct(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **предупреждение**: независимо от языкового стандарта системы, это эквивалентно `((SDL_isgraph(x)) && (!SDL_isalnum(x)))`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isgraph
  са: SDL_isalnum

  </details>

  **Реализация C:** [SDL_stdlib.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-515)

  Источник: [SDL_stdinc.h:2273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2273) · [SDL_stdinc.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_949dbb37f55efcb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ispunct](https://wiki.libsdl.org/SDL3/SDL_ispunct) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L8520)

  Сообщить, является ли символ пробелом.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isspace`](../../docs/core_catalog/bindings/text.lm2#L8520):**

  ```lm2
  text\sdl\isspace(input_x)
  ```

  <a id="worked-capi_139e67dc32d16993"></a>
  **Пример на LMX · `SDL_isspace`**

  Нужно распознать табуляцию между полями. Её код равен 9.

  ```lm2
  FieldSpace:
      return: int
      run:
          int: ascii 9
          return: text\sdl\isspace(ascii)
  ```

  Функция возвращает ненулевое значение. Табуляция относится к пробельным символам.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **предупреждение**: независимо от языкового стандарта системы, как истинные будут считаться только следующие значения ASCII:

  - пробел (0x20)
  - вкладка (0x09)
  - новая строка (0x0A)
  - вертикальная вкладка (0x0B)
  - подача формы (0x0C)
  - возврат (0x0D)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-516)

  Источник: [SDL_stdinc.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2291) · [SDL_stdinc.h:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_139e67dc32d16993).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isspace](https://wiki.libsdl.org/SDL3/SDL_isspace) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L8527)

  Сообщите, если символ находится в верхнем регистре.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isupper`](../../docs/core_catalog/bindings/text.lm2#L8527):**

  ```lm2
  text\sdl\isupper(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 'A' до 'Z'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-517)

  Источник: [SDL_stdinc.h:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2313) · [SDL_stdinc.h:2326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b75543ca3c56666).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isupper](https://wiki.libsdl.org/SDL3/SDL_isupper) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8534)

  Сообщает, является ли символ шестнадцатеричной цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8534):**

  ```lm2
  text\sdl\isxdigit(input_x)
  ```

  <a id="worked-capi_b0462f057799f0c6"></a>
  **Пример на LMX · `SDL_isxdigit`**

  В шестнадцатеричном числе встретилась буква `F` с кодом 70.

  ```lm2
  HexCheck:
      return: int
      run:
          int: ascii 70
          return: text\sdl\isxdigit(ascii)
  ```

  Ненулевой ответ подтверждает, что буква допустима.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 'A' до 'F', 'a'  до 'f' и от '0' до '9'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-514)

  Источник: [SDL_stdinc.h:2258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2258) · [SDL_stdinc.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0462f057799f0c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isxdigit](https://wiki.libsdl.org/SDL3/SDL_isxdigit) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8342)

  Найдите в string UTF-8  первый instance определенной подстроки без учета регистра.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8342):**

  ```lm2
  text\sdl\strcasestr(input_haystack input_needle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  Поскольку он обрабатывает Unicode, он ожидает, что string будут правильно сформированы UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество символов замены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1134)

  Источник: [SDL_stdinc.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3336) · [SDL_stdinc.h:3362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3d2b4d83ffb1f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strcasestr](https://wiki.libsdl.org/SDL3/SDL_strcasestr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L8541)

  Преобразуйте строчные английские буквы ASCII в строчные.

  **Результат:** версия x в нижнем регистре или x, если преобразование недоступно.

  **Форма вызова [`SDL_tolower`](../../docs/core_catalog/bindings/text.lm2#L8541):**

  ```lm2
  text\sdl\tolower(input_x)
  ```

  <a id="worked-capi_fac8fd49f6cb5dbe"></a>
  **Пример на LMX · `SDL_tolower`**

  Переведём латинскую букву `A` в нижний регистр.

  ```lm2
  LowercaseInitial:
      return: int
      run:
          int: ascii 65
          return: text\sdl\tolower(ascii)
  ```

  Получаем код 97, соответствующий букве `a`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'A' до 'Z' в нижний регистр.

  Эта function возвращает эквивалент `x` в нижнем регистре. Если символ невозможно преобразовать или он уже записан в нижнем регистре, эта function возвращает `x`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-523)

  Источник: [SDL_stdinc.h:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2401) · [SDL_stdinc.h:2417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fac8fd49f6cb5dbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_tolower](https://wiki.libsdl.org/SDL3/SDL_tolower) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L8548)

  Преобразуйте строчные английские буквы ASCII в прописные.

  **Результат:** версия x с заглавной буквы или x, если преобразование недоступно.

  **Форма вызова [`SDL_toupper`](../../docs/core_catalog/bindings/text.lm2#L8548):**

  ```lm2
  text\sdl\toupper(input_x)
  ```

  <a id="worked-capi_46fb09b6926885c5"></a>
  **Пример на LMX · `SDL_toupper`**

  Переведём латинскую букву `z` в верхний регистр.

  ```lm2
  UppercaseInitial:
      return: int
      run:
          int: ascii 122
          return: text\sdl\toupper(ascii)
  ```

  Результат равен 90. Это код буквы `Z`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'a' до 'z' в верхний регистр.

  Эта function возвращает эквивалент `x` в верхнем регистре. Если символ невозможно преобразовать или он уже записан в верхнем регистре, эта function возвращает `x`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-522)

  Источник: [SDL_stdinc.h:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2383) · [SDL_stdinc.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46fb09b6926885c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_toupper](https://wiki.libsdl.org/SDL3/SDL_toupper) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L962)

  Удалить все пробелы из string

  **Результат:** pointer на нулевой ограничитель целевой string.

  **Форма вызова [`apr_collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L962):**

  ```lm2
  text\apr\collapse_spaces(input_dest input_src)
  ```

  **Реализация C:** [apr_cpystrn.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-220)

  Источник: [apr_strings.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L210) · [apr_strings.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac42ff0a28855383).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3795)

  Только ASCII

  **Форма вызова [`gb_str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3795):**

  ```lm2
  text\gb\str_to_lower(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6068)

  Источник: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ae75548ca9d4ef6b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_lower](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3800)

  **Форма вызова [`gb_str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3800):**

  ```lm2
  text\gb\str_to_upper(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6076)

  Источник: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2aa812a11733b99e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_to_upper](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3394)

  **Форма вызова [`gb_string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3394):**

  ```lm2
  text\gb\string_available_space(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6583)

  Источник: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_78e6105312da72fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_available_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3674)

  **Форма вызова [`gb_string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3674):**

  ```lm2
  text\gb\string_make_space_for(input_str input_add_len)
  ```

  **Реализация в заголовке:** [gb.h:6655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6655)

  Источник: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_13fffaa52c3e8748).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_make_space_for](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1446)

  **Форма вызова [`lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1446):**

  ```lm2
  text\ea_libc\lmx_ea_isalnum(input_ch)
  ```

  **Реализация C:** [isalnum.c:5 (isalnum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalnum.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e5bc4b24504078cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1451)

  **Форма вызова [`lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1451):**

  ```lm2
  text\ea_libc\lmx_ea_isalpha(input_ch)
  ```

  **Реализация C:** [isalpha.c:5 (isalpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalpha.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3b4535afa504ce1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1456)

  **Форма вызова [`lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1456):**

  ```lm2
  text\ea_libc\lmx_ea_isascii(input_ch)
  ```

  **Реализация C:** [isascii.c:5 (isascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisascii.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_cd2e82028847f303).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1461)

  **Форма вызова [`lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1461):**

  ```lm2
  text\ea_libc\lmx_ea_isblank(input_ch)
  ```

  **Реализация C:** [isblank.c:5 (isblank)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisblank.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_387a25d37a5c0768).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1466)

  **Форма вызова [`lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1466):**

  ```lm2
  text\ea_libc\lmx_ea_iscntrl(input_ch)
  ```

  **Реализация C:** [iscntrl.c:5 (iscntrl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fiscntrl.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_68c5efc446c2355c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1471)

  **Форма вызова [`lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1471):**

  ```lm2
  text\ea_libc\lmx_ea_isdigit(input_ch)
  ```

  **Реализация C:** [isdigit.c:5 (isdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisdigit.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_9a2aed75c5c48fc4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1476)

  **Форма вызова [`lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1476):**

  ```lm2
  text\ea_libc\lmx_ea_isgraph(input_ch)
  ```

  **Реализация C:** [isgraph.c:5 (isgraph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisgraph.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_88d2a49b6601dc3d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1481)

  **Форма вызова [`lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1481):**

  ```lm2
  text\ea_libc\lmx_ea_islower(input_ch)
  ```

  **Реализация C:** [islower.c:5 (islower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fislower.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_dae5ed49158f2718).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1486)

  **Форма вызова [`lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1486):**

  ```lm2
  text\ea_libc\lmx_ea_isprint(input_ch)
  ```

  **Реализация C:** [isprint.c:5 (isprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisprint.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_444249b92f83877b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1491)

  **Форма вызова [`lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1491):**

  ```lm2
  text\ea_libc\lmx_ea_ispunct(input_ch)
  ```

  **Реализация C:** [ispunct.c:5 (ispunct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fispunct.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4837bc69ae28d6db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1496)

  **Форма вызова [`lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1496):**

  ```lm2
  text\ea_libc\lmx_ea_isspace(input_ch)
  ```

  **Реализация C:** [isspace.c:5 (isspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisspace.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_70b7e7aaec43040c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1501)

  **Форма вызова [`lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1501):**

  ```lm2
  text\ea_libc\lmx_ea_isupper(input_ch)
  ```

  **Реализация C:** [isupper.c:5 (isupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisupper.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c06fee2119988cf1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1506)

  **Форма вызова [`lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1506):**

  ```lm2
  text\ea_libc\lmx_ea_isxdigit(input_ch)
  ```

  **Реализация C:** [isxdigit.c:5 (isxdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisxdigit.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a0ad1e46f99deb5a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1511)

  **Форма вызова [`lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1511):**

  ```lm2
  text\ea_libc\lmx_ea_toascii(input_ch)
  ```

  **Реализация C:** [toascii.c:5 (toascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoascii.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_83bf3228014ee731).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1516)

  **Форма вызова [`lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1516):**

  ```lm2
  text\ea_libc\lmx_ea_tolower(input_ch)
  ```

  **Реализация C:** [tolower.c:5 (tolower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftolower.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_5ade8e04ec5676be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1521)

  **Форма вызова [`lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1521):**

  ```lm2
  text\ea_libc\lmx_ea_toupper(input_ch)
  ```

  **Реализация C:** [toupper.c:5 (toupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoupper.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_d2556c868cc855f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3971)

  Получите хэш-значение для безрегистрового содержимого string.

  **Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3971):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
  ```

  **Реализация в заголовке:** [libwapcaplet.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308)

  Источник: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_7995c4ac604c4f7b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_caseless_hash_value](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L4001)

  Получите строчную букву lwc_string от заданного lwc_string.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L4001):**

  ```lm2
  text\libwapcaplet\lwc_string_tolower(input_str input_ret)
  ```

  **Реализация C:** [libwapcaplet.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-168)

  Источник: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_f0ca87d2c53bdd5c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_tolower](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

<a id="purpose-comparison"></a>
## Сравнение и поиск

Сравнение определяет порядок строк, поиск — позицию символа или подстроки. Варианты с ограничением длины читают заданный диапазон; регистронезависимое сравнение выбирают явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Сравниваемые строки, искомый символ или множество разрешённых/запрещённых символов. Flags выбирает режим сопоставления, matchlength получает длину найденного участка. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8375)

  Сравните две string UTF-8  с нулевым завершением, без учета регистра.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8375):**

  ```lm2
  text\sdl\strcasecmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  Поскольку это обрабатывает Unicode, ожидается, что string будет правильно сформированной UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество символов замены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1381)

  Источник: [SDL_stdinc.h:3886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3886) · [SDL_stdinc.h:3912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c5412a4a933e780).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strcasecmp](https://wiki.libsdl.org/SDL3/SDL_strcasecmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L8618)

  Найдите в string первый instance определенного byte.

  **Результат:** pointer на первый instance `c` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strchr`](../../docs/core_catalog/bindings/text.lm2#L8618):**

  ```lm2
  text\sdl\strchr(input_str input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдено запрошенное значение byte или null terminator-терминатор, завершающий string.

  Обратите внимание, что это ищет _bytes_, а не _characters_, поэтому вы не можете сопоставить код Unicode > 255, независимо от кодировки символов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1067)

  Источник: [SDL_stdinc.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3254) · [SDL_stdinc.h:3272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae8d062bc7667be0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strchr](https://wiki.libsdl.org/SDL3/SDL_strchr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L8384)

  Сравните две string UTF-8  с нулевым завершением.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strcmp`](../../docs/core_catalog/bindings/text.lm2#L8384):**

  ```lm2
  text\sdl\strcmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за особенностей кодирования UTF-8 encoding это будет работать со string Unicode, поскольку по сути эта function просто сравнивает byte, пока не встретит символ, заканчивающийся нулем. Также из-за особенностей UTF-8,  это можно использовать с SDL_qsort() для размещения string (примерно) в алфавитном порядке.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1342)

  Источник: [SDL_stdinc.h:3836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3836) · [SDL_stdinc.h:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbd3656442acc778).

  **По теме:** [DevDocs: strcmp (связанная операция C)](https://devdocs.io/c/string/byte/strcmp) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strcmp](https://wiki.libsdl.org/SDL3/SDL_strcmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8594)

  Сравните две string UTF-8  без учета регистра, вплоть до количества byte.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8594):**

  ```lm2
  text\sdl\strncasecmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  Поскольку он обрабатывает Unicode, он ожидает, что string будет правильно сформированной UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество символов замены.

  Обратите внимание: хотя эта function предназначена для использования с UTF-8, `maxlen`
  , указано ограничение _byte_! Если предел попадает в середину многобайтовой последовательности UTF-8 , он может преобразовать часть последнего символа в один или несколько символов Юникода U+FFFD (REPLACEMENT CHARACTER) , чтобы не переполнять buffer.

  `maxlen` указывает максимальное количество byte для сравнения; если string соответствуют этому количеству byte (или обе соответствуют null terminator-терминатору до этого количества byte), они будут считаться равными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1386)

  Источник: [SDL_stdinc.h:3915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3915) · [SDL_stdinc.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_562063819a1d6e7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strncasecmp](https://wiki.libsdl.org/SDL3/SDL_strncasecmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L8604)

  Сравните две string UTF-8  длиной до нескольких byte.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strncmp`](../../docs/core_catalog/bindings/text.lm2#L8604):**

  ```lm2
  text\sdl\strncmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за особенностей кодирования UTF-8 encoding это будет работать со string Unicode, поскольку по сути эта function просто сравнивает byte, пока не встретит символ, заканчивающийся нулем. Также из-за особенностей UTF-8,  это можно использовать с SDL_qsort() для размещения string (примерно) в алфавитном порядке.

  Обратите внимание: хотя эта function предназначена для использования с UTF-8, , она выполняет побайтовое сравнение, а `maxlen` задает предел _byte_! Если предел оказывается в середине многобайтовой последовательности UTF-8 , сравниваться будет только часть последнего символа.

  `maxlen` указывает максимальное количество byte для сравнения; если string соответствуют этому количеству byte (или обе соответствуют null terminator-терминатору до этого количества byte), они будут считаться равными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1361)

  Источник: [SDL_stdinc.h:3856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3856) · [SDL_stdinc.h:3884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e444bc77700641b0).

  **По теме:** [DevDocs: strncmp (связанная операция C)](https://devdocs.io/c/string/byte/strncmp) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strncmp](https://wiki.libsdl.org/SDL3/SDL_strncmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L8626)

  Найдите в string последний instance определенного byte.

  **Результат:** pointer на последний instance `c` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strrchr`](../../docs/core_catalog/bindings/text.lm2#L8626):**

  ```lm2
  text\sdl\strrchr(input_str input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск должен продолжаться до тех пор, пока не будет найден null terminator-терминатор, завершающий string.

  Обратите внимание, что это ищет _bytes_, а не _characters_, поэтому вы не можете сопоставить код Unicode > 255, независимо от кодировки символов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1087)

  Источник: [SDL_stdinc.h:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3274) · [SDL_stdinc.h:3291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37898827164a8027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strrchr](https://wiki.libsdl.org/SDL3/SDL_strrchr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L8350)

  Найдите в string первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strstr`](../../docs/core_catalog/bindings/text.lm2#L8350):**

  ```lm2
  text\sdl\strstr(input_haystack input_needle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдена запрошенная подстрока или null terminator-терминатор, завершающий string.

  Обратите внимание, что при этом ищутся string _bytes_, а не _characters_, поэтому поиск неверных и неполных последовательностей UTF-8  разрешен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1125)

  Источник: [SDL_stdinc.h:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3293) · [SDL_stdinc.h:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abe86cc98825c506).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strstr](https://wiki.libsdl.org/SDL3/SDL_strstr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L227)

  Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

  **Форма вызова [`apr_cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L227):**

  ```lm2
  text\apr\cstr_casecmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает integer больше, равно или меньше 0 в зависимости от того, считается ли `str1` большим, равным или меньшим, чем `str2.`.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-283)

  Источник: [apr_cstr.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L149) · [apr_cstr.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_44941b95dfee448e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L300)

  Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

  **Форма вызова [`apr_cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L300):**

  ```lm2
  text\apr\cstr_casecmpn(input_str1 input_str2 input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает integer больше, равно или меньше 0 в зависимости от того, считается ли `str1` большим, равным или меньшим, чем `str2.`.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-300)

  Источник: [apr_cstr.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L163) · [apr_cstr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_25c75f872f774a49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L365)

  Возвращает `TRUE`, если `str` соответствует любому из элементов `list`, списка из нуля или более шаблонов glob.

  **Форма вызова [`apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L365):**

  ```lm2
  text\apr\cstr_match_glob_list(input_str input_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-78)

  Источник: [apr_cstr.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L99) · [apr_cstr.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62136220c38a4d21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L372)

  Возвращает `TRUE` тогда и только тогда, когда `str` точно соответствует любому из элементов `list.`.

  **Форма вызова [`apr_cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L372):**

  ```lm2
  text\apr\cstr_match_list(input_str input_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-94)

  Источник: [apr_cstr.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L107) · [apr_cstr.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a7de0f68b5cca661).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L318)

  Попробуйте сопоставить string с заданным шаблоном, верните APR_SUCCESS, если соответствует, иначе верните APR_FNM_NOMATCH. Обратите внимание, что не существует такого понятия, как незаконный шаблон.

  **Форма вызова [`apr_fnmatch`](../../docs/core_catalog/bindings/text.lm2#L318):**

  ```lm2
  text\apr\fnmatch(input_pattern input_strings input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если все flag не установлены, шаблон интерпретируется следующим образом:

  PATTERN: обратная косая черта, за которой следует любой символ, включая еще одну обратную косую черту.
  MATCHES: Именно этот персонаж.

  PATTERN: ?
  MATCHES: Любой одиночный символ.

  PATTERN: *
  MATCHES: Любая последовательность из нуля или более символов. (Обратите внимание, что несколько
  *s в строке эквивалентны единице.)

  PATTERN: Любой символ, кроме \?*[ или \ в конце шаблона. MATCHES: Именно этот символ. (С учетом регистра.)

  PATTERN: [за которым следует описание class, а затем ] MATCHES: один символ, описываемый описанием class.
  (Никогда не совпадает, если описание class доходит до конца строки без символа ].) Если первым символом описания class является ^ или !, смысл описания меняется на противоположный. Остальная часть описания class представляет собой список отдельных символов или пар символов, разделенных знаком -. Перед любым из этих символов может стоять обратная косая черта, которая игнорируется; это позволяет вам использовать символы ] и - в class символов, а также ^ и ! в начале.

  Шаблон соответствует одному символу, если он является одним из перечисленных символов или попадает в один из перечисленных диапазонов (включительно, с учетом регистра). Диапазоны, в которых первый символ больше второго, допустимы, но никогда не совпадают. Краевые случаи: [] никогда не соответствует, а [^] и [!] всегда совпадают, не потребляя символ.

  Обратите внимание, что эти шаблоны пытаются найти всю строку, а не просто найти подстроку, соответствующую шаблону.

  </details>

  **Реализация C:** [apr_fnmatch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=ru#line-194)

  Источник: [apr_fnmatch.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L65) · [apr_fnmatch.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c503ed2843a35086).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L213)

  Определите, является ли данный шаблон регулярным выражением.

  **Результат:** ненулевое значение, если в шаблоне есть какие-либо символы-шарики

  **Форма вызова [`apr_fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L213):**

  ```lm2
  text\apr\fnmatch_test(input_pattern)
  ```

  <a id="worked-capi_02268407ea42fabc"></a>
  **Пример на LMX · `apr_fnmatch_test`**

  Сверим ответ `fnmatch_test` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed text\apr\fnmatch_test(pattern)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [apr_fnmatch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=ru#line-405)

  Источник: [apr_fnmatch.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L123) · [apr_fnmatch.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_02268407ea42fabc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L391)

  Найдите в каталоге все файлы, соответствующие указанному шаблону. Возвращенный array может быть пустым, даже если был возвращен APR_SUCCESS.

  **Результат:** APR_SUCCESS, если ошибок обработки не произошло, в противном случае error code APR.

  **Форма вызова [`apr_match_glob`](../../docs/core_catalog/bindings/text.lm2#L391):**

  ```lm2
  text\apr\match_glob(input_dir_pattern input_result input_p)
  ```

  **Реализация C:** [apr_fnmatch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=ru#line-438)

  Источник: [apr_fnmatch.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L130) · [apr_fnmatch.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1b1e1cff6f6941f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L160)

  Выполните сравнение двух string в естественном порядке, игнорируя регистр string.

  **Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

  **Форма вызова [`apr_strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L160):**

  ```lm2
  text\apr\strnatcasecmp(input_a input_b)
  ```

  **Реализация C:** [apr_strnatcmp.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strnatcmp.c&lang=ru#line-146)

  Источник: [apr_strings.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L78) · [apr_strings.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_632ed7047bb42203).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L169)

  Выполните естественное сравнение двух string.

  **Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

  **Форма вызова [`apr_strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L169):**

  ```lm2
  text\apr\strnatcmp(input_a input_b)
  ```

  **Реализация C:** [apr_strnatcmp.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strnatcmp.c&lang=ru#line-139)

  Источник: [apr_strings.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L68) · [apr_strings.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4e856cdebc56894).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L3254)

  **Форма вызова [`gb_strcmp`](../../docs/core_catalog/bindings/text.lm2#L3254):**

  ```lm2
  text\gb\strcmp(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [gb.h:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6149)

  Источник: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1d5586ee8f9f0df3).

  **По теме:** [DevDocs: strcmp (связанная операция C)](https://devdocs.io/c/string/byte/strcmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strcmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3380)

  **Форма вызова [`gb_string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3380):**

  ```lm2
  text\gb\string_are_equal(input_lhs input_rhs)
  ```

  **Реализация в заголовке:** [gb.h:6691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6691)

  Источник: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8697b21451608327).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_are_equal](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L3448)

  **Форма вызова [`gb_strncmp`](../../docs/core_catalog/bindings/text.lm2#L3448):**

  ```lm2
  text\gb\strncmp(input_s1 input_s2 input_len)
  ```

  **Реализация в заголовке:** [gb.h:6217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6217)

  Источник: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_608a47ff2673f4f5).

  **По теме:** [DevDocs: strncmp (связанная операция C)](https://devdocs.io/c/string/byte/strncmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strncmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1560)

  **Форма вызова [`lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1560):**

  ```lm2
  text\ea_libc\lmx_ea_strchr(input_s input_c)
  ```

  **Реализация C:** [strchr.c:7 (strchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3a6fd19398f31ffe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1566)

  **Форма вызова [`lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1566):**

  ```lm2
  text\ea_libc\lmx_ea_strchrnul(input_s input_c)
  ```

  **Реализация C:** [strchrnul.c:13 (__strchrnul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchrnul.c&lang=ru#line-13)

  Источник: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_0d5d07337858b7a6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1368)

  **Форма вызова [`lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1368):**

  ```lm2
  text\ea_libc\lmx_ea_strcmp(input_a input_b)
  ```

  **Реализация C:** [strcmp.c:12 (strcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcmp.c&lang=ru#line-12)

  Источник: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_f16b3223a7de23a8).

  **По теме:** [DevDocs: strcmp (связанная операция C)](https://devdocs.io/c/string/byte/strcmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1418)

  **Форма вызова [`lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1418):**

  ```lm2
  text\ea_libc\lmx_ea_strcspn(input_s input_reject)
  ```

  **Реализация C:** [strcspn.c:8 (strcspn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcspn.c&lang=ru#line-8)

  Источник: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4b4594aaf822e48b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

  <a id="scenario-more_systems_ea_overlap_move"></a>
  **Удалить префикс с перекрытием областей памяти**

  В строке «prefix:value» найдём двоеточие и сдвинем значение к началу. memmove корректно работает, когда исходная и целевая области перекрываются.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsEaOverlapMove:
      return: int
      run:
          []char: buffer "prefix:value"
          size_t: prefix text\ea_libc\lmx_ea_strcspn(@buffer[0] ":")
          Standard\assert(prefix = 6)
          size_t: remaining text\ea_libc\lmx_ea_strlen(@buffer[0]) - prefix
          Standard\assert(os\memory\ea_libc\lmx_ea_memmove(@buffer[0] @buffer[prefix + 1] remaining) = @buffer[0])
          Standard\assert(text\ea_libc\lmx_ea_strlen(@buffer[0]) = 5 && Standard\strcmp(@buffer[0] "value") = 0)
          Standard\puts("overlapping move: prefix:value -> value")
          return: 0
  ```

  Получится строка «value» длиной 5. Завершающий нулевой байт переносится вместе с содержимым.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.lm3&lang=ru&ref=main#line-1)

- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1535)

  **Форма вызова [`lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1535):**

  ```lm2
  text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
  ```

  **Реализация C:** [strncmp.c:12 (strncmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrncmp.c&lang=ru#line-12)

  Источник: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_893acb003324ce93).

  **По теме:** [DevDocs: strncmp (связанная операция C)](https://devdocs.io/c/string/byte/strncmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1572)

  **Форма вызова [`lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1572):**

  ```lm2
  text\ea_libc\lmx_ea_strrchr(input_s input_c)
  ```

  **Реализация C:** [strrchr.c:7 (strrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_fe23867f572ba5f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1396)

  **Форма вызова [`lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1396):**

  ```lm2
  text\ea_libc\lmx_ea_strspn(input_s input_accept)
  ```

  **Реализация C:** [strspn.c:7 (strspn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrspn.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4727878fa1459595).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1407)

  **Форма вызова [`lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1407):**

  ```lm2
  text\ea_libc\lmx_ea_strstr(input_s input_needle)
  ```

  **Реализация C:** [strstr.c:38 (strstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrstr.c&lang=ru#line-38)

  Источник: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_aed8f20708db2b49).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3987)

  Проверьте, равны ли две интернированные string без учета регистра.

  **Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3987):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
  ```

  **Реализация в заголовке:** [libwapcaplet.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243)

  Источник: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_f546403665630b2b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_caseless_isequal](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L9574)

  Скомпилируйте шаблон string регулярного выражения в array regex_t.

  **Форма вызова [`re_compile`](../../docs/core_catalog/bindings/text.lm2#L9574):**

  ```lm2
  text\tiny_regex_c\re_compile(input_pattern)
  ```

  **Реализация C:** [re.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-109)

  Источник: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_857e86208a906625).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: tiny_regex_c: re_compile](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L9589)

  Найдите совпадения с шаблоном txt внутри текста (сначала скомпилируется автоматически).

  **Форма вызова [`re_match`](../../docs/core_catalog/bindings/text.lm2#L9589):**

  ```lm2
  text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Публичные function:

  </details>

  **Реализация C:** [re.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-73)

  Источник: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_25f09bf8f4ed9160).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: tiny_regex_c: re_match](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)

  <a id="scenario-data_regex_extract_price"></a>
  **Найти цену в строке**

  Регулярное выражение задаёт одну или несколько цифр, точку и ровно две цифры после неё. Поиск возвращает начало совпадения и записывает его длину в отдельную переменную.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  RegexExtractPrice:
      return: int
      run:
          []char: pricePattern "[0-9]+\\.[0-9][0-9]\0"
          []char: inputBytes "price: 12.50 EUR\0"
          const_char_ptr: input @inputBytes[0]
          int: length 0
          int: offset text\re_match(@pricePattern[0], input, @length)
          Standard\assert(offset = 7 && length = 5)
          Standard\assert(Standard\memcmp(@inputBytes[offset], "12.50", length) = 0)
          Standard\assert(Standard\memcmp(@inputBytes[offset] "12.50" length) = 0)
          Standard\puts("price: 12.50")
          return: 0
  ```

  В строке price: 12.50 EUR совпадение начинается с байта 7 и занимает 5 байт. Печатаем только найденный фрагмент: price: 12.50.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.lm3&lang=ru&ref=main#line-1)

- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9604)

  Найдите совпадения скомпилированного шаблона внутри текста.

  **Форма вызова [`re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9604):**

  ```lm2
  text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
  ```

  **Реализация C:** [re.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-78)

  Источник: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_c96d28a23380a292).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: tiny_regex_c: re_matchp](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

  <a id="scenario-data_regex_reuse_pattern"></a>
  **Проверить несколько кодов одним шаблоном**

  Один раз подготовим шаблон кода из двух заглавных букв, дефиса и трёх цифр. Начало и конец строки включены в условие, поэтому лишний суффикс тоже считается ошибкой.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  RegexReusePattern:
      return: int
      run:
          []char: codePattern "^[A-Z][A-Z]-[0-9][0-9][0-9]$\0"
          []char: firstCode "AB-123\0"
          []char: secondCode "ZX-009\0"
          []char: lowercaseCode "ab-123\0"
          []char: extendedCode "AB-123x\0"
          text\tiny_regex_c\re_t: pattern text\re_compile(@codePattern[0])
          int: length 0
          Standard\assert(pattern != 0)
          Standard\assert(text\re_matchp(pattern, @firstCode[0], @length) = 0 && length = 6)
          Standard\assert(text\re_matchp(pattern, @secondCode[0], @length) = 0 && length = 6)
          Standard\assert(text\re_matchp(pattern, @lowercaseCode[0], @length) = -1)
          Standard\assert(text\re_matchp(pattern, @extendedCode[0], @length) = -1)
          Standard\puts("codes: 2 accepted, 2 rejected")
          return: 0
  ```

  Коды AB-123 и ZX-009 проходят, ab-123 и AB-123x — нет. Используется один подготовленный шаблон tiny-regex-c; отдельного освобождения он не требует.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_25f09bf8f4ed9160"></a>
### Пример на LMX · `re_match`

Найдём одно или несколько подряд идущих `a` в строке `caaab`. Передадим две строки C, `a+` и `caaab`, и место под длину совпадения.

```lm2
FindRun:
    const_char_ptr: pattern
    const_char_ptr: subject
    @int: matchLength
    return: int
    run:
        return: text\tiny_regex_c\re_match(pattern subject matchLength)
```

Функция возвращает смещение 1 и записывает в `matchLength` длину 3. Искомый участок — `aaa`.

[`re_match`](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_25f09bf8f4ed9160) · [Исходные данные](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L81)

**Практические примеры**

- [Найти цену в строке](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#scenario-data_regex_extract_price)
- [Проверить несколько кодов одним шаблоном](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#scenario-data_regex_reuse_pattern)

<a id="purpose-editing"></a>
## Копирование, соединение и изменение

Копирование и соединение требуют достаточной ёмкости назначения. Функции выделения возвращают новый буфер, а ограниченные варианты отдельно сообщают длину или оставшееся место по своему контракту.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Назначение и источники копирования/соединения с длинами. Vec/nvec задаёт набор частей; sep_chars и chop_whitespace управляют разделением и обрезкой. |

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L8434)

  Выделить копию string.

  **Результат:** pointer на вновь выделенную string.

  **Форма вызова [`SDL_strdup`](../../docs/core_catalog/bindings/text.lm2#L8434):**

  ```lm2
  text\sdl\strdup(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом выделяется достаточно места для копии `str` с нулевым символом в конце, используя SDL_malloc, а затем копируется string в это пространство.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1008)

  Источник: [SDL_stdinc.h:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3148) · [SDL_stdinc.h:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61e0d5479bf73690).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strdup](https://wiki.libsdl.org/SDL3/SDL_strdup) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strlcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e)

  Объединить string.

  **Результат:** длина (в символах, исключая нулевой признак) string в `dst` плюс длина `src`.

  **Форма вызова `SDL_strlcat`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function добавляет до `maxlen` - SDL_strlen(dst) — символы 1 от `src` до конца string в `dst`, затем добавляет нулевой знак завершения.

  `src` и `dst` не должны перекрываться.

  Если `maxlen` - SDL_strlen(dst) - 1 меньше или равно 0, то `dst` не изменяется.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlcpy

  </details>

  **Реализация C:** [SDL_string.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-994)

  Источник: [SDL_stdinc.h:3120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3120) · [SDL_stdinc.h:3146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d8465f49144ab5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strlcat](https://wiki.libsdl.org/SDL3/SDL_strlcat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2)

  Скопируйте string.

  **Результат:** длина (в символах, исключая нулевой знак-терминатор) `src`.

  **Форма вызова `SDL_strlcpy`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function копирует до `maxlen` - 1  символов из `src` в `dst`, а затем добавляет нулевой знак завершения.

  Если `maxlen` равен 0, символы не копируются и нулевой знак завершения не записывается.

  Если вы хотите скопировать string UTF-8 , но вам необходимо убедиться, что многобайтовые последовательности не обрезаются, рассмотрите возможность использования SDL_utf8strlcpy().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlcat
  са: SDL_utf8strlcpy

  </details>

  **Реализация C:** [SDL_string.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-926)

  Источник: [SDL_stdinc.h:3063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3063) · [SDL_stdinc.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bfecf8331e20cb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strlcpy](https://wiki.libsdl.org/SDL3/SDL_strlcpy) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L8740)

  Выделите копию string длиной до n символов.

  **Результат:** pointer на вновь выделенную string.

  **Форма вызова [`SDL_strndup`](../../docs/core_catalog/bindings/text.lm2#L8740):**

  ```lm2
  text\sdl\strndup(input_str input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом выделяется достаточно места для копии `str` с нулевым завершением, вплоть до `maxlen` byte, с использованием SDL_malloc, а затем копируется string в это пространство.

  Если длина string превышает `maxlen` byte, возвращаемая string будет иметь длину `maxlen` byte плюс null terminator-терминатор, который не включается в подсчет.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1018)

  Источник: [SDL_stdinc.h:3166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3166) · [SDL_stdinc.h:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4b97f2346d72da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strndup](https://wiki.libsdl.org/SDL3/SDL_strndup) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L980)

  Скопируйте до dst_size символов из src в dst; не копирует терминатор NUL в src, но всегда завершает dst с помощью NUL, несмотря ни на что.

  **Результат:** pointer на признак конца NUL string назначения, dst

  **Форма вызова [`apr_cpystrn`](../../docs/core_catalog/bindings/text.lm2#L980):**

  ```lm2
  text\apr\cpystrn(input_dst input_src input_dst_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание на различия между этой function и strncpy():
  1) strncpy() не всегда завершает работу NUL; apr_cpystrn() делает.
  2) strncpy() дополняет string назначения NUL, что часто не требуется; apr_cpystrn() — нет.
  3) strncpy() возвращает pointer на начало string dst; apr_cpystrn() возвращает pointer на терминатор NUL dst, чтобы разрешить проверку на усечение.

  </details>

  **Реализация C:** [apr_cpystrn.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-46)

  Источник: [apr_strings.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L185) · [apr_strings.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_19c1783d5f276695).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L480)

  Аналогично apr_cstr_split(), но добавляется к существующему `array` вместо создания нового. Выделите скопированные подстроки в `pool` (т. е. вызывающая сторона решает, передавать ли `array`->pool как `pool` или нет).

  **Форма вызова [`apr_cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L480):**

  ```lm2
  text\apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-30)

  Источник: [apr_cstr.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L86) · [apr_cstr.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fb196e7cfc44af2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L813)

  Дублировать блок memory.

  **Результат:** Новый блок memory или NULL, если m == NULL.

  **Форма вызова [`apr_pmemdup`](../../docs/core_catalog/bindings/text.lm2#L813):**

  ```lm2
  text\apr\pmemdup(input_p input_m input_n)
  ```

  **Реализация C:** [apr_strings.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-112)

  Источник: [apr_strings.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L127) · [apr_strings.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f54519932b76938a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrcat`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade)

  Объединение нескольких string с выделением memory из пула... string для объединения. Последняя string должна быть NULL.

  **Результат:** Новая string

  **Форма вызова `apr_pstrcat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_strings.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-123)

  Источник: [apr_strings.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L141) · [apr_strings.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57214cabfddf0ade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L896)

  Объединить несколько string, указанных в векторе в стиле writev.

  **Результат:** Новая string

  **Форма вызова [`apr_pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L896):**

  ```lm2
  text\apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
  ```

  **Реализация C:** [apr_strings.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-177)

  Источник: [apr_strings.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L153) · [apr_strings.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5d4ac8c23534e143).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L658)

  дублировать string в memory, выделенную из пула

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrdup`](../../docs/core_catalog/bindings/text.lm2#L658):**

  ```lm2
  text\apr\pstrdup(input_p input_s)
  ```

  **Реализация C:** [apr_strings.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-69)

  Источник: [apr_strings.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L89) · [apr_strings.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_10bbc57a0873c1a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L676)

  Создайте string с нулевым завершением, скопировав последовательность символов и добавив нулевой byte. Это более быстрая альтернатива apr_pstrndup(), которую можно использовать, когда вы знаете, что дублируемая string действительно содержит 'n' или более символов. Если string может содержать меньше символов, используйте apr_pstrndup().

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L676):**

  ```lm2
  text\apr\pstrmemdup(input_p input_s input_n)
  ```

  **Реализация C:** [apr_strings.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-99)

  Источник: [apr_strings.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L97) · [apr_strings.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70c18b1ef91f5938).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L687)

  Дублировать не более n символов string в memory, выделенную из пула; новая string будет завершаться NUL. Объем memory, выделенной из пула, равен длине возвращаемой string, включая терминатор NUL.

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrndup`](../../docs/core_catalog/bindings/text.lm2#L687):**

  ```lm2
  text\apr\pstrndup(input_p input_s input_n)
  ```

  **Реализация C:** [apr_strings.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-82)

  Источник: [apr_strings.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L115) · [apr_strings.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3fc2951dc009fa86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L3746)

  **Форма вызова [`gb_str_concat`](../../docs/core_catalog/bindings/text.lm2#L3746):**

  ```lm2
  text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
  ```

  **Реализация в заголовке:** [gb.h:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6284)

  Источник: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_767bad30d6031f5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_str_concat](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L3686)

  **Форма вызова [`gb_strcpy`](../../docs/core_catalog/bindings/text.lm2#L3686):**

  ```lm2
  text\gb\strcpy(input_dest input_source)
  ```

  **Реализация в заголовке:** [gb.h:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6156)

  Источник: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a552847d2b016ece).

  **По теме:** [DevDocs: strcpy (связанная операция C)](https://devdocs.io/c/string/byte/strcpy) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3389)

  **Форма вызова [`gb_string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3389):**

  ```lm2
  text\gb\string_allocation_size(input_str)
  ```

  <a id="worked-capi_7ee94d32bf1689aa"></a>
  **Пример на LMX · `gb_string_allocation_size`**

  Соберём входные данные для `string_allocation_size` в одном описании метода.

  ```lm2
  ReadStringAllocationSize:
      text\gb\gbString_const: str
      return: text\gb\isize
      run:
          return: text\gb\string_allocation_size(str)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:6685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6685)

  Источник: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7ee94d32bf1689aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_allocation_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L3662)

  **Форма вызова [`gb_string_append`](../../docs/core_catalog/bindings/text.lm2#L3662):**

  ```lm2
  text\gb\string_append(input_str input_other)
  ```

  **Реализация в заголовке:** [gb.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6594)

  Источник: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7e4aad9d53d1a70b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

- [`text\string_append_fmt`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720)

  **Форма вызова `gb_string_append_fmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:6625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6625)

  Источник: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_65b4a0d41341f720).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append_fmt](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3650)

  **Форма вызова [`gb_string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3650):**

  ```lm2
  text\gb\string_append_length(input_str input_other input_num_bytes)
  ```

  **Реализация в заголовке:** [gb.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6596)

  Источник: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_606c6d997b2cd81f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3636)

  **Форма вызова [`gb_string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3636):**

  ```lm2
  text\gb\string_appendc(input_str input_other)
  ```

  **Реализация в заголовке:** [gb.h:6612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6612)

  Источник: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1a8916caeac40b05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_appendc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3578)

  **Форма вызова [`gb_string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3578):**

  ```lm2
  text\gb\string_duplicate(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:6578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6578)

  Источник: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f0ec5dc28dff3e1d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_duplicate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L3625)

  **Форма вызова [`gb_string_trim`](../../docs/core_catalog/bindings/text.lm2#L3625):**

  ```lm2
  text\gb\string_trim(input_str input_cut_set)
  ```

  **Реализация в заголовке:** [gb.h:6709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6709)

  Источник: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_12c22550d462ce20).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_trim](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3345)

  **Форма вызова [`gb_string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3345):**

  ```lm2
  text\gb\string_trim_space(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6734)

  Источник: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_40565e9e92a13e7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_trim_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3727)

  **Форма вызова [`gb_strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3727):**

  ```lm2
  text\gb\strlcpy(input_dest input_source input_len)
  ```

  **Реализация в заголовке:** [gb.h:6182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6182)

  Источник: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0d1429514e532727).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strlcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L3714)

  **Форма вызова [`gb_strncpy`](../../docs/core_catalog/bindings/text.lm2#L3714):**

  ```lm2
  text\gb\strncpy(input_dest input_source input_len)
  ```

  **Реализация в заголовке:** [gb.h:6166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6166)

  Источник: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6a7064eff66fc27a).

  **По теме:** [DevDocs: strncpy (связанная операция C)](https://devdocs.io/c/string/byte/strncpy) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strncpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1427)

  **Форма вызова [`lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1427):**

  ```lm2
  text\ea_libc\lmx_ea_strdup(input_s)
  ```

  **Реализация C:** [strdup.c:42 (strdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrdup.c&lang=ru#line-42)

  Источник: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4c096699a7ad0c90).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1622)

  **Форма вызова [`lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1622):**

  ```lm2
  text\ea_libc\lmx_ea_strndup(input_s input_n)
  ```

  **Реализация C:** [strndup.c:41 (strndup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrndup.c&lang=ru#line-41)

  Источник: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_af70e9b7496fadeb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L4019)

  Интернировать подстроку.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L4019):**

  ```lm2
  text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Интернировать подпоследовательность предоставленного ::lwc_string.

  </details>

  **Реализация C:** [libwapcaplet.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-152)

  Источник: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6572edc5705ca087).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_intern_substring](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

<a id="purpose-tokenization"></a>
## Разделение и разбор

Разбиение выделяет части строки по разделителям. Экранирование готовит текст для конкретного формата — URI, XML, shell или LDAP; его правила выбирают по месту последующего использования.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `len`, `slen`, `srclen`, `bufsize` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Результат экранирования/разбора, символы и флаги выбранного формата. Sep задаёт разделитель, token_context/cont сохраняет позицию между вызовами разбиения. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L335)

  Разделите `input` на подстроки, интерпретируя любой char из `sep` как разделитель token.

  **Форма вызова [`apr_cstr_split`](../../docs/core_catalog/bindings/text.lm2#L335):**

  ```lm2
  text\apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает array копий этих подстрок (простая константа char*), выделяя как array, так и копии в `pool.`.

  Ни один из элементов, добавленных в array, не содержит символов `sep_chars`, и ни один из новых элементов не является пустым (таким образом, возможно, что возвращаемый array будет иметь нулевую длину).

  Если `chop_whitespace` равен TRUE, удалите начальные и конечные пробелы из возвращаемых string.

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-67)

  Источник: [apr_cstr.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L65) · [apr_cstr.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_da04f6f860128155).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L406)

  Получите следующий token из `*str`, интерпретируя любой char из `sep` как разделитель token. Разделители в начале `str` будут пропущены. Возвращает pointer на начало первого token в `*str` или NULL, если token не осталось. Изменяет `str` таким образом, что следующий вызов вернет следующий token.

  **Форма вызова [`apr_cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L406):**

  ```lm2
  text\apr\cstr_tokenize(input_sep input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: содержимое `*str` может быть изменено с помощью этой function.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-110)

  Источник: [apr_cstr.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L114) · [apr_cstr.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a61220feb4e1dbd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L1049)

  Экранирование управляющих символов в строке, как это выполняется командой оболочки 'echo'. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_echo`](../../docs/core_catalog/bindings/text.lm2#L1049):**

  ```lm2
  text\apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой символ, отличный от ascii, будет закодирован как «\\xHH», где HH — шестнадцатеричный код символа.

  Если кавычка не равна нулю, символ кавычки double также будет экранирован.

  </details>

  **Реализация C:** [apr_escape.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-831)

  Источник: [apr_escape.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L303) · [apr_escape.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c75ccc117ee11c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L1069)

  Примените кодировку объекта к string. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_entity`](../../docs/core_catalog/bindings/text.lm2#L1069):**

  ```lm2
  text\apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если toasc не равен нулю, любой символ, отличный от ascii, будет закодирован как «%\#ddd;», где ddd — десятичный код символа.

  </details>

  **Реализация C:** [apr_escape.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-526)

  Источник: [apr_escape.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L237) · [apr_escape.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f75cd60bbac14859).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1165)

  Преобразование двоичных данных в шестнадцатеричную кодировку.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

  **Форма вызова [`apr_escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1165):**

  ```lm2
  text\apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
  ```

  **Реализация C:** [apr_escape.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-980)

  Источник: [apr_escape.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L345) · [apr_escape.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9feb97c3afad6cd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1185)

  Примените экранирование LDAP к двоичным данным. Символы из RFC4514 и RFC4515 экранируются своими шестнадцатеричными эквивалентами.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

  **Форма вызова [`apr_escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1185):**

  ```lm2
  text\apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
  ```

  **Реализация C:** [apr_escape.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1144)

  Источник: [apr_escape.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L397) · [apr_escape.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce0dbe7f794cfc9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L1028)

  Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808. Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_path`](../../docs/core_catalog/bindings/text.lm2#L1028):**

  ```lm2
  text\apr\escape_path(input_escaped input_path input_slen input_partial input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлен партиал, os_escape_path() предполагает, что путь будет добавлен к чему-то, содержащему '/' (и, следовательно, не имеет префикса "./").

  </details>

  **Реализация C:** [apr_escape.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-369)

  Источник: [apr_escape.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L168) · [apr_escape.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1776000e12102593).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L1087)

  Выход из сегмента пути, как определено в RFC1808.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L1087):**

  ```lm2
  text\apr\escape_path_segment(input_escaped input_str input_slen input_len)
  ```

  **Реализация C:** [apr_escape.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-301)

  Источник: [apr_escape.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L144) · [apr_escape.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_72e952d197f1cf64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L1097)

  Выполните экранирование оболочки для предоставленной string.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_shell`](../../docs/core_catalog/bindings/text.lm2#L1097):**

  ```lm2
  text\apr\escape_shell(input_escaped input_str input_slen input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экранирование оболочки приводит к тому, что перед символами ставится префикс «\».

  </details>

  **Реализация C:** [apr_escape.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-41)

  Источник: [apr_escape.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L73) · [apr_escape.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0460221c9d7632a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L1107)

  Урленкодируйте string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1..

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или если движение было NULL.

  **Форма вызова [`apr_escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L1107):**

  ```lm2
  text\apr\escape_urlencoded(input_escaped input_str input_slen input_len)
  ```

  **Реализация C:** [apr_escape.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-452)

  Источник: [apr_escape.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L211) · [apr_escape.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bab85f5ed6b14f12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L501)

  Разберите параметры, инициализированные apr_getopt_init().

  **Результат:** При выходе есть четыре потенциальных значения статуса. Они:

  APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

  **Форма вызова [`apr_getopt`](../../docs/core_catalog/bindings/text.lm2#L501):**

  ```lm2
  text\apr\getopt(input_os input_opts input_option_ch input_option_arg)
  ```

  **Реализация C:** [getopt.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=ru#line-71)

  Источник: [apr_getopt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L106) · [apr_getopt.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb3298ea05feb940).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1217)

  Инициализируйте argument для анализа с помощью apr_getopt(). argument 3 и 4 чаще всего представляют собой argc и argv из main(argc, argv). Параметр (*os)->errfn инициализируется значением fprintf(stderr..., но может быть переопределен.

  **Форма вызова [`apr_getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1217):**

  ```lm2
  text\apr\getopt_init(input_os input_cont input_argc input_argv)
  ```

  **Реализация C:** [getopt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=ru#line-40)

  Источник: [apr_getopt.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L94) · [apr_getopt.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d9d7b53a30c3592).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L528)

  Анализируйте параметры, инициализированные функцией apr_getopt_init(), принимая длинные параметры, начинающиеся с "--", в дополнение к односимвольным параметрам, начинающимся с "-".

  **Результат:** При выходе есть четыре потенциальных значения статуса.   Они:

  APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

  Когда возвращается APR_SUCCESS, os->ind возвращает index первого argument, не являющегося опцией.  В случае ошибки сообщение будет выведено на стандартный вывод, если для параметра os->err установлено значение 0.  Если для os->interleave установлено ненулевое значение, параметры могут идти после argument, а os->argv будет переставлен так, чтобы в конце оставались argument, не являющиеся параметрами (исходный argv не затрагивается).

  **Форма вызова [`apr_getopt_long`](../../docs/core_catalog/bindings/text.lm2#L528):**

  ```lm2
  text\apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
  ```

  **Реализация C:** [getopt.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=ru#line-200)

  Источник: [apr_getopt.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L125) · [apr_getopt.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0c1366c721fc4af2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L352)

  Отобразите приглашение и прочитайте пароль со стандартного ввода. Если введенный пароль необходимо обрезать, чтобы он поместился в предоставленный buffer, будет возвращен APR_ENAMETOOLONG. Обратите внимание, что параметр bufsize передается по ссылке без причины; его значение никогда не будет изменено function apr_password_get().

  **Форма вызова [`apr_password_get`](../../docs/core_catalog/bindings/text.lm2#L352):**

  ```lm2
  text\apr\password_get(input_prompt input_pwbuf input_bufsize)
  ```

  **Реализация C:** [apr_getpass.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpasswd%2Fapr_getpass.c&lang=ru#line-232)

  Источник: [apr_lib.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L178) · [apr_lib.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08b2fd8c4cf62db8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L744)

  Экранируйте управляющие символы в строке, как это выполняется командой оболочки 'echo', и возвращайте результаты из пула. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L744):**

  ```lm2
  text\apr\pescape_echo(input_p input_str input_quote)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой символ, отличный от ascii, будет закодирован как «\\xHH», где HH — шестнадцатеричный код символа.

  Если кавычка не равна нулю, символ кавычки double также будет экранирован.

  </details>

  **Реализация C:** [apr_escape.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-961)

  Источник: [apr_escape.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L325) · [apr_escape.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_439c88530ec57253).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L762)

  Примените кодировку объекта к string, возвращая результат из пула. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L762):**

  ```lm2
  text\apr\pescape_entity(input_p input_str input_toasc)
  ```

  **Реализация C:** [apr_escape.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-638)

  Источник: [apr_escape.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L256) · [apr_escape.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef04623a076492de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L831)

  Преобразуйте двоичные данные в шестнадцатеричную кодировку и возвращайте результаты из пула.

  **Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

  **Форма вызова [`apr_pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L831):**

  ```lm2
  text\apr\pescape_hex(input_p input_src input_slen input_colon)
  ```

  **Реализация C:** [apr_escape.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1013)

  Источник: [apr_escape.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L357) · [apr_escape.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8026b71bc847ee57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L850)

  Примените экранирование LDAP к двоичным данным и верните результаты из пула. Символы из RFC4514 и RFC4515 экранируются их шестнадцатеричными эквивалентами.

  **Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

  **Форма вызова [`apr_pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L850):**

  ```lm2
  text\apr\pescape_ldap(input_p input_src input_slen input_flags)
  ```

  **Реализация C:** [apr_escape.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1195)

  Источник: [apr_escape.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L411) · [apr_escape.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_98649d336583e089).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L726)

  Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808, возвращая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

  **Форма вызова [`apr_pescape_path`](../../docs/core_catalog/bindings/text.lm2#L726):**

  ```lm2
  text\apr\pescape_path(input_p input_str input_partial)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

  Если установлен партиал, os_escape_path() предполагает, что путь будет добавлен к чему-то, содержащему '/' (и, следовательно, не имеет префикса "./").

  </details>

  **Реализация C:** [apr_escape.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-433)

  Источник: [apr_escape.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L190) · [apr_escape.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67f6e595732efb9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L614)

  Выход из сегмента пути, как определено в RFC1808, с возвратом результата из пула.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L614):**

  ```lm2
  text\apr\pescape_path_segment(input_p input_str)
  ```

  **Реализация C:** [apr_escape.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-350)

  Источник: [apr_escape.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L157) · [apr_escape.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5ec4c2fc29c4905b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L623)

  Выполните экранирование оболочки для предоставленной string, вернув результат из пула.

  **Результат:** закодированная string, выделенная из пула, или исходная string, если не было экранирования или string была NULL.

  **Форма вызова [`apr_pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L623):**

  ```lm2
  text\apr\pescape_shell(input_p input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экранирование оболочки приводит к тому, что перед символами ставится префикс «\».

  Если ни один символ не был экранирован, возвращается исходная string.

  </details>

  **Реализация C:** [apr_escape.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-100)

  Источник: [apr_escape.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L88) · [apr_escape.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e3f5be933867d5a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L633)

  Urlencode — string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1,, возвращающая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

  **Форма вызова [`apr_pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L633):**

  ```lm2
  text\apr\pescape_urlencoded(input_p input_str)
  ```

  <a id="worked-capi_2f4f6874bb5ca484"></a>
  **Пример на LMX · `apr_pescape_urlencoded`**

  Сохраним адрес, возвращённый `pescape_urlencoded`, и проверим его перед обращением к данным.

  ```lm2
  const_char_ptr: address text\apr\pescape_urlencoded(p str)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_escape.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-508)

  Источник: [apr_escape.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L225) · [apr_escape.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f4f6874bb5ca484).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L645)

  Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L645):**

  ```lm2
  text\apr\punescape_entity(input_p input_str)
  ```

  **Реализация C:** [apr_escape.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-813)

  Источник: [apr_escape.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L288) · [apr_escape.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfd8f651bff7f9bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L781)

  Преобразуйте шестнадцатеричную кодировку в двоичные данные и верните результаты из пула. Если между парами шестнадцатеричных цифр появляется символ двоеточия, он будет проигнорирован.

  **Результат:** buffer, выделенный из пула в случае успеха, или NULL, если src был NULL, или присутствовал неверный символ.

  **Форма вызова [`apr_punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L781):**

  ```lm2
  text\apr\punescape_hex(input_p input_str input_colon input_len)
  ```

  **Реализация C:** [apr_escape.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1124)

  Источник: [apr_escape.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L383) · [apr_escape.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4b6935b0cc14a460).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L709)

  Отменяет экранирование URL, оставляя зарезервированные символы нетронутыми и возвращая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если никакие символы не декодированы, или NULL, если найдена неверная escape-последовательность или если найден символ в запрещенном списке, или если исходная string была NULL.

  **Форма вызова [`apr_punescape_url`](../../docs/core_catalog/bindings/text.lm2#L709):**

  ```lm2
  text\apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
  ```

  **Реализация C:** [apr_escape.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-252)

  Источник: [apr_escape.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L124) · [apr_escape.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8911c3512dc69be3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L441)

  Преобразуйте argument программы из одной string в array string, заканчивающийся pointer NULL.

  **Форма вызова [`apr_tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L441):**

  ```lm2
  text\apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
  ```

  **Реализация C:** [apr_cpystrn.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-87)

  Источник: [apr_strings.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L219) · [apr_strings.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3ee8a3f6ef50feaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L1127)

  Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L1127):**

  ```lm2
  text\apr\unescape_entity(input_unescaped input_str input_slen input_len)
  ```

  **Реализация C:** [apr_escape.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-660)

  Источник: [apr_escape.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L270) · [apr_escape.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a15ab67580cd2856).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L461)

  Преобразование шестнадцатеричной string в двоичные данные.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL, или APR_BADCH, если присутствует нешестнадцатеричный символ.

  **Форма вызова [`apr_unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L461):**

  ```lm2
  text\apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
  ```

  **Реализация C:** [apr_escape.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1032)

  Источник: [apr_escape.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L370) · [apr_escape.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_322dab08ab10f540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L1005)

  Удаляет экранирование URL, оставляя зарезервированные символы нетронутыми.

  **Результат:** APR_SUCCESS в случае успеха, APR_NOTFOUND, если символы не декодированы или string имеет вид NULL, APR_EINVAL , если найдена неверная escape-последовательность, APR_BADCH, если найден символ в запрещенном списке.

  **Форма вызова [`apr_unescape_url`](../../docs/core_catalog/bindings/text.lm2#L1005):**

  ```lm2
  text\apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
  ```

  **Реализация C:** [apr_escape.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-139)

  Источник: [apr_escape.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L103) · [apr_escape.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9a334432cc364e84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

Число можно записать в строку или разобрать из неё с выбранным основанием и форматом. Ryū поддерживает кратчайшую запись, восстанавливающую исходное floating-point значение, и варианты с заданной точностью. Длина результата и завершающий NUL задаются интерфейсом.

### Разбор чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `text`, `src` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Основание числа, место конца разбора и допустимые границы. Delim/saveptr/state обслуживают отдельные операции последовательного разбиения текста. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L8412)

  Разберите `double` из string.

  **Результат:** разобранный `double`.

  **Форма вызова [`SDL_atof`](../../docs/core_catalog/bindings/text.lm2#L8412):**

  ```lm2
  text\sdl\atof(input_str)
  ```

  <a id="worked-capi_0777016e825c90a8"></a>
  **Пример на LMX · `SDL_atof`**

  В строке C weight записано 2.75 килограмма. Переведём массу в граммы.

  ```lm2
  double: kilos text\sdl\atof(weight)
  double: grams kilos * 1000.0
  ```

  Получим 2750 г. Десятичный разделитель в исходной строке — точка.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат вызова `SDL_atof(str)` эквивалентен `SDL_strtod(str, NULL)`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_strtol
  са: SDL_strtoul
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod

  </details>

  **Реализация C:** [SDL_string.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1263)

  Источник: [SDL_stdinc.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3648) · [SDL_stdinc.h:3668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0777016e825c90a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_atof](https://wiki.libsdl.org/SDL3/SDL_atof) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L8423)

  Разберите `int` из string.

  **Результат:** разобранный `int`.

  **Форма вызова [`SDL_atoi`](../../docs/core_catalog/bindings/text.lm2#L8423):**

  ```lm2
  text\sdl\atoi(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат вызова `SDL_atoi(str)` эквивалентен `(int)SDL_strtol(str, NULL, 10)`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atof
  са: SDL_strtol
  са: SDL_strtoul
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_itoa

  </details>

  **Реализация C:** [SDL_string.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1254)

  Источник: [SDL_stdinc.h:3625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3625) · [SDL_stdinc.h:3646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7407eab5e5593636).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_atoi](https://wiki.libsdl.org/SDL3/SDL_atoi) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sscanf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f)

  Это работает точно так же, как sscanf(), но не требует доступа к среде выполнения C.

  **Результат:** количество элементов, соответствующих string format.

  **Форма вызова `SDL_sscanf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сканируйте string, сопоставляя ее со string format, преобразуя каждый элемент '%' и сохраняя его в pointer, предоставленных через переменные argument.

  ... список pointer на значения, которые необходимо заполнить сканируемыми элементами.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1393)

  Источник: [SDL_stdinc.h:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4092) · [SDL_stdinc.h:4107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f03b9f72039052f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_sscanf](https://wiki.libsdl.org/SDL3/SDL_sscanf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L8657)

  Разберите `double` из string.

  **Результат:** проанализированный `double` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtod`](../../docs/core_catalog/bindings/text.lm2#L8657):**

  ```lm2
  text\sdl\strtod(input_str input_endp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function дает меньше гарантий, чем среда выполнения C `strtod`:

  - Гарантируется поддержка только десятичной записи. Обработка научной и шестнадцатеричной записи не определена.
  - Можно ли разобрать INF и NAN, не уточняется.
  - Точность результата не указана.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoll
  са: SDL_strtoul
  са: SDL_strtoull

  </details>

  **Реализация C:** [SDL_string.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1328)

  Источник: [SDL_stdinc.h:3807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3807) · [SDL_stdinc.h:3834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3834)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afbb07ff70dd9296).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strtod](https://wiki.libsdl.org/SDL3/SDL_strtod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8817)

  Это работает точно так же, как strtok_r(), но не требует доступа к среде выполнения C.

  **Результат:** pointer на следующий token или NULL, если token не осталось.

  **Форма вызова [`SDL_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8817):**

  ```lm2
  text\sdl\strtok_r(input_str input_delim input_saveptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разбейте string на серию token.

  Чтобы начать токенизацию новой string, `str` должен быть адресом string, отличной от NULL, для начала токенизации. Будущие вызовы для получения следующего token из той же string должны указывать NULL.

  Обратите внимание, что эта function перезапишет фрагменты `str` нулевыми символами, чтобы разделить их на token. Эту function нельзя использовать с константными string/string, доступными read-only!

  `saveptr` просто должен указывать на `char *`, который можно перезаписать; SDL будет использовать это для сохранения состояния токенизации между вызовами. Он инициализируется, если `str` не является NULL, и используется для возобновления токенизации, когда `str` равен NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_strtokr.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_strtokr.c&lang=ru#line-24)

  Источник: [SDL_stdinc.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3364) · [SDL_stdinc.h:3391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbc7a0273498042f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strtok_r](https://wiki.libsdl.org/SDL3/SDL_strtok_r) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L8675)

  Разберите `long` из string.

  **Результат:** проанализированный `long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtol`](../../docs/core_catalog/bindings/text.lm2#L8675):**

  ```lm2
  text\sdl\strtol(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `long`, результат ограничивается минимальным и максимальным представимыми значениями `long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtoul
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_ltoa
  са: SDL_wcstol

  </details>

  **Реализация C:** [SDL_string.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1272)

  Источник: [SDL_stdinc.h:3670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3670) · [SDL_stdinc.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a73dd07805b93c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strtol](https://wiki.libsdl.org/SDL3/SDL_strtol) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L8692)

  Разберите `long long` из string.

  **Результат:** проанализированный `long long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoll`](../../docs/core_catalog/bindings/text.lm2#L8692):**

  ```lm2
  text\sdl\strtoll(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `long long`, результат ограничивается минимальным и максимальным представимыми значениями `long long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoul
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_lltoa

  </details>

  **Реализация C:** [SDL_string.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1300)

  Источник: [SDL_stdinc.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3739) · [SDL_stdinc.h:3770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c20edce08038cb6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strtoll](https://wiki.libsdl.org/SDL3/SDL_strtoll) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L8709)

  Разберите `unsigned long` из string.

  **Результат:** проанализированный `unsigned long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoul`](../../docs/core_catalog/bindings/text.lm2#L8709):**

  ```lm2
  text\sdl\strtoul(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `unsigned long`, результат ограничивается максимально представимым значением `unsigned long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_ultoa

  </details>

  **Реализация C:** [SDL_string.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1286)

  Источник: [SDL_stdinc.h:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3704) · [SDL_stdinc.h:3735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_302ef9ea76893ffa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strtoul](https://wiki.libsdl.org/SDL3/SDL_strtoul) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L8726)

  Разберите `unsigned long long` из string.

  **Результат:** проанализированный `unsigned long long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoull`](../../docs/core_catalog/bindings/text.lm2#L8726):**

  ```lm2
  text\sdl\strtoull(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `unsigned long long`, результат ограничивается максимально представимым значением `unsigned long long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoll
  са: SDL_strtoul
  са: SDL_strtod
  са: SDL_ulltoa

  </details>

  **Реализация C:** [SDL_string.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1314)

  Источник: [SDL_stdinc.h:3772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3772) · [SDL_stdinc.h:3804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bfa45d3c0e5a30c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_strtoull](https://wiki.libsdl.org/SDL3/SDL_strtoull) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8642)

  Это работает точно так же, как vsscanf(), но не требует доступа к среде выполнения C.

  **Результат:** количество элементов, соответствующих string format.

  **Форма вызова [`SDL_vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8642):**

  ```lm2
  text\sdl\vsscanf(input_text input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_sscanf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  NOLINTNEXTLINE(parameter читаемости, не являющийся константой)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_string.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1404) · [SDL_string.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1443)

  Источник: [SDL_string.c:1442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L1442) · [SDL_stdinc.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7b793038ed1152f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_vsscanf](https://wiki.libsdl.org/SDL3/SDL_vsscanf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L180)

  проанализировать числовую string по основанию 10 в числовое значение 64-bit. Эквивалент apr_strtoi64(buf, (char**)NULL, 10).

  **Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

  **Форма вызова [`apr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L180):**

  ```lm2
  text\apr\atoi64(input_buf)
  ```

  **Реализация C:** [apr_strings.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-355)

  Источник: [apr_strings.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L355) · [apr_strings.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1816d53010ddb39e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1199)

  Разберите string C `str` в битовое число 32 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1199):**

  ```lm2
  text\apr\cstr_atoi(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoi64().

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-379)

  Источник: [apr_cstr.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L214) · [apr_cstr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_34cd3dcb19149a75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L542)

  Разберите string C `str` в битовое число 64 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L542):**

  ```lm2
  text\apr\cstr_atoi64(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoi64().

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-374)

  Источник: [apr_cstr.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L203) · [apr_cstr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cfe5c5a79504024b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L563)

  Разберите string C `str` в битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

  **Форма вызова [`apr_cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L563):**

  ```lm2
  text\apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы в `str` пропускаются в зависимости от локали.
  После этого string может содержать необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе.
  Если после числовых цифр есть еще символы, возвращается ошибка.

  Если `base` равен нулю, то ведущий префикс «0x» или «0X» означает шестнадцатеричное число, в противном случае ведущий префикс '0' означает восьмеричное (реализовано, хотя и не документировано, в apr_strtoi64() в APR 0.9.0  через 1.5.0), , иначе используется десятичная система счисления.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-354)

  Источник: [apr_cstr.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L179) · [apr_cstr.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67a569395887c8c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L931)

  Разберите string C `str` в unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

  **Форма вызова [`apr_cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L931):**

  ```lm2
  text\apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы в `str` пропускаются в зависимости от локали.
  После этого string может содержать необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе.
  Если после числовых цифр есть еще символы, возвращается ошибка.

  Если `base` равен нулю, то ведущий префикс «0x» или «0X» означает шестнадцатеричное число, в противном случае ведущий '0' означает восьмеричное число (как это реализовано, хотя и не документировано, в apr_strtoi64(), в противном случае используйте десятичную систему счисления.

  предупреждение: реализация возвращает APR_ERANGE, если проанализированное число больше APR_INT64_MAX, даже если оно не больше `maxval.`.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-318)

  Источник: [apr_cstr.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L225) · [apr_cstr.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_edd19154dbe31d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L585)

  Преобразуйте числовую string в числовое значение apr_off_t. *безопасность type концевых разрывов; где *buf — константа, *end необходимо объявить как const в APR 2.0

  **Форма вызова [`apr_strtoff`](../../docs/core_catalog/bindings/text.lm2#L585):**

  ```lm2
  text\apr\strtoff(input_offset input_buf input_end input_base)
  ```

  **Реализация C:** [apr_strings.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-236)

  Источник: [apr_strings.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L319) · [apr_strings.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dd159736f622e34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L426)

  проанализировать числовую string в числовое значение 64-bit

  **Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

  **Форма вызова [`apr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L426):**

  ```lm2
  text\apr\strtoi64(input_buf input_end input_base)
  ```

  **Реализация C:** [apr_strings.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-244)

  Источник: [apr_strings.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L338) · [apr_strings.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_512a8872340ea112).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L1145)

  Разделите string на отдельные token с нулевым завершением. token в string разделяются одним или несколькими символами из argument sep.

  **Результат:** Следующий token из string

  **Форма вызова [`apr_strtok`](../../docs/core_catalog/bindings/text.lm2#L1145):**

  ```lm2
  text\apr\strtok(input_str input_sep input_last)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: состояние 'last' указывает на завершающий NUL char  последнего token, в противном случае оно указывает на символ, следующий за текущим token (все последовательные или пустые вхождения sep пропускаются при последующем вызове apr_strtok).  Поэтому можно избежать определения strlen(), следуя следующей логике; токлен = последний - ретвал; если (*последний) --toklen;

  </details>

  **Реализация C:** [apr_strtok.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strtok.c&lang=ru#line-27)

  Источник: [apr_strings.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L230) · [apr_strings.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d47d5b4be968b85e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L3700)

  **Форма вызова [`gb_strtok`](../../docs/core_catalog/bindings/text.lm2#L3700):**

  ```lm2
  text\gb\strtok(input_output input_src input_delimit)
  ```

  **Реализация в заголовке:** [gb.h:6230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6230)

  Источник: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_03c141618fd14d3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_strtok](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1634)

  **Форма вызова [`lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1634):**

  ```lm2
  text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
  ```

  **Реализация C:** [strtok.c:103 (strtok)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=ru#line-103)

  Источник: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c386dfe19cc64895).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1648)

  **Форма вызова [`lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1648):**

  ```lm2
  text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
  ```

  **Реализация C:** [strtok.c:43 (__strtok_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=ru#line-43)

  Источник: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c9c6d0a2e021197d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1586)

  **Форма вызова [`lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1586):**

  ```lm2
  text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
  ```

  **Реализация C:** [strtoll.c:43 (strtoll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoll.c&lang=ru#line-43)

  Источник: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_200a47fe616baea8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1599)

  **Форма вызова [`lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1599):**

  ```lm2
  text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
  ```

  **Реализация C:** [strtoull.c:44 (strtoull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoull.c&lang=ru#line-44)

  Источник: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6d1f6cefc50d5e7f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

### Кратчайшие и точные десятичные формы

| Аргументы | Назначение и использование |
| --- | --- |
| `result`, `d`, `f`, `precision` | Преобразуемое floating-point число и буфер результата Ryū. Precision задаёт число десятичных разрядов у fixed/exp-вариантов; кратчайшие варианты выбирают запись автоматически. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L8178)

  **Форма вызова [`d2exp`](../../docs/core_catalog/bindings/text.lm2#L8178):**

  ```lm2
  text\ryu\d2exp(input_d input_precision)
  ```

  **Реализация C:** [d2fixed.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-814)

  Источник: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_11025e2f6345f24a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2exp](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8217)

  **Форма вызова [`d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8217):**

  ```lm2
  text\ryu\d2exp_buffered(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-809)

  Источник: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_77ce8f061c5aaffe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2exp_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8198)

  **Форма вызова [`d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8198):**

  ```lm2
  text\ryu\d2exp_buffered_n(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-566)

  Источник: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_cdbcbe22a8a84fae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2exp_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L8184)

  **Форма вызова [`d2fixed`](../../docs/core_catalog/bindings/text.lm2#L8184):**

  ```lm2
  text\ryu\d2fixed(input_d input_precision)
  ```

  **Реализация C:** [d2fixed.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-557)

  Источник: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_b5fb26a82ffe72f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2fixed](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8224)

  **Форма вызова [`d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8224):**

  ```lm2
  text\ryu\d2fixed_buffered(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-552)

  Источник: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_72fc51554d93895d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2fixed_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8205)

  **Форма вызова [`d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8205):**

  ```lm2
  text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-358)

  Источник: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_186a896bcd88ac05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2fixed_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

  <a id="scenario-more_data_ryu_decimal"></a>
  **Записать десятичную цену и малое число**

  Запишем цену с двумя цифрами после точки и отдельно представим малое число в краткой форме. Варианты buffered_n возвращают число записанных байтов без завершающего нуля.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  RyuDecimal:
      return: int
      run:
          [32]char: price
          [32]char: small
          int: priceLength text\d2fixed_buffered_n(12.5, 2, @price[0])
          int: smallLength text\d2s_buffered_n(0.000000125, @small[0])
          Standard\assert(priceLength > 0 && priceLength < 32)
          Standard\assert(smallLength > 0 && smallLength < 32)
          price[priceLength] := 0
          small[smallLength] := 0
          Standard\assert(Standard\strcmp(@price[0], "12.50") = 0)
          Standard\assert(Standard\strcmp(@small[0], "1.25E-7") = 0)
          Standard\puts("price 12.50; small 1.25E-7")
          return: 0
  ```

  Добавим нуль в свободную ячейку каждого буфера и проверим строки 12.50 и 1.25E-7. Фиксированная точность подходит для вывода цены, краткая запись сохраняет значение числа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.lm3&lang=ru&ref=main#line-1)

- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L8134)

  **Форма вызова [`d2s`](../../docs/core_catalog/bindings/text.lm2#L8134):**

  ```lm2
  text\ryu\d2s(input_f)
  ```

  <a id="worked-capi_fd0a3185c5797f11"></a>
  **Пример на LMX · `d2s`**

  Сохраним адрес, возвращённый `d2s`, и проверим его перед обращением к данным.

  ```lm2
  @char: address text\ryu\d2s(f)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [d2s.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-505)

  Источник: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_fd0a3185c5797f11).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8166)

  **Форма вызова [`d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8166):**

  ```lm2
  text\ryu\d2s_buffered(input_f input_result)
  ```

  **Реализация C:** [d2s.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-498)

  Источник: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_ff5cc0f5708b61df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8156)

  **Форма вызова [`d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8156):**

  ```lm2
  text\ryu\d2s_buffered_n(input_f input_result)
  ```

  **Реализация C:** [d2s.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-454)

  Источник: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_03546f11cfae0158).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L8144)

  **Форма вызова [`f2s`](../../docs/core_catalog/bindings/text.lm2#L8144):**

  ```lm2
  text\ryu\f2s(input_f)
  ```

  **Реализация C:** [f2s.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-341)

  Источник: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_21c07d03e1e746aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: f2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8246)

  **Форма вызова [`f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8246):**

  ```lm2
  text\ryu\f2s_buffered(input_f input_result)
  ```

  **Реализация C:** [f2s.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-334)

  Источник: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_8caf7ed9e43a3908).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: f2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8236)

  **Форма вызова [`f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8236):**

  ```lm2
  text\ryu\f2s_buffered_n(input_f input_result)
  ```

  **Реализация C:** [f2s.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-308)

  Источник: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_f03718d55ca214de).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: f2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

<a id="example-capi_03546f11cfae0158"></a>
#### Пример на LMX · `d2s_buffered_n`

Запишем число 1 в научной форме. Подготовим доступный для записи буфер `buffer` не меньше 25 байтов.

```lm2
ScientificText:
    @char: buffer
    return: int
    run:
        double: value 1.0
        return: text\ryu\d2s_buffered_n(value buffer)
```

Первые три байта содержат `1E0`. Функция возвращает длину 3 и не дописывает нуль в конце.

[`d2s_buffered_n`](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_03546f11cfae0158) · [Исходные данные](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L76)

**Практические примеры**

- [Записать десятичную цену и малое число](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#scenario-more_data_ryu_decimal)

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

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_snprintf(), за исключением того, что он выделяет buffer, достаточно большой для хранения выходной string от имени вызывающего объекта.

  В случае успеха эта function возвращает количество byte (не символов), составляющих выходную string, не считая null terminator-терминатора, и устанавливает `*strp` в вновь выделенную string.

  В случае ошибки эта function возвращает отрицательное число, а значение `*strp` не определено.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  ... список значений, которые будут использоваться со string format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2422)

  Источник: [SDL_stdinc.h:4236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4236) · [SDL_stdinc.h:4263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49ce7cb7384a3cb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_asprintf](https://wiki.libsdl.org/SDL3/SDL_asprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L8769)

  Преобразовать integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_itoa`](../../docs/core_catalog/bindings/text.lm2#L8769):**

  ```lm2
  text\sdl\itoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о возможных отрицательных знаках, null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_uitoa
  са: SDL_ltoa
  са: SDL_lltoa

  </details>

  **Реализация C:** [SDL_string.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1161)

  Источник: [SDL_stdinc.h:3454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3454) · [SDL_stdinc.h:3480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f0bee43c199ca5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_itoa](https://wiki.libsdl.org/SDL3/SDL_itoa) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L8801)

  Преобразуйте длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_lltoa`](../../docs/core_catalog/bindings/text.lm2#L8801):**

  ```lm2
  text\sdl\lltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о возможных отрицательных знаках, null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ulltoa
  са: SDL_itoa
  са: SDL_ltoa

  </details>

  **Реализация C:** [SDL_string.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1212)

  Источник: [SDL_stdinc.h:3568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3568) · [SDL_stdinc.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94acb0d997a0e048).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_lltoa](https://wiki.libsdl.org/SDL3/SDL_lltoa) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L8785)

  Преобразуйте длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ltoa`](../../docs/core_catalog/bindings/text.lm2#L8785):**

  ```lm2
  text\sdl\ltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о возможных отрицательных знаках, null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ultoa
  са: SDL_itoa
  са: SDL_lltoa

  </details>

  **Реализация C:** [SDL_string.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1170)

  Источник: [SDL_stdinc.h:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3510) · [SDL_stdinc.h:3536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87ab87e440bb8324).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ltoa](https://wiki.libsdl.org/SDL3/SDL_ltoa) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d)

  Это работает точно так же, как snprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte, которые необходимо записать, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отформатируйте string размером до `maxlen`-1 bytes, преобразуя каждый элемент '%' со значениями, предоставленными через переменные argument.

  Хотя некоторые среды выполнения C различаются в том, как обращаться со слишком большими string, эта function завершает вывод null terminator, рассматривая нулевой терминатор как часть счетчика `maxlen`. Обратите внимание: если `maxlen` равен нулю, byte не будут записаны вообще.

  Эта function возвращает число _bytes_ (не _characters_), которое необходимо записать, исключая null terminator-терминатор. Если возвращается число >= `maxlen`, это означает, что выходная string была усечена. Отрицательное return value означает, что произошла ошибка.

  Ссылка на pointer выходной string на элемент format является неопределенным поведением.

  ... список значений, которые будут использоваться со string format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1805)

  Источник: [SDL_stdinc.h:4128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4128) · [SDL_stdinc.h:4159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbb01960bda9cd5d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_snprintf](https://wiki.libsdl.org/SDL3/SDL_snprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\swprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683)

  Это работает точно так же, как swprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество широких символов, которые следует записать, не считая null terminator-терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_swprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отформатируйте широкую string значений до `maxlen`-1 wchar_t , преобразуя каждый элемент '%' со значениями, предоставленными через переменные argument.

  Хотя некоторые среды выполнения C различаются в том, как обращаться со слишком большими string, эта function завершает вывод null terminator, рассматривая нулевой терминатор как часть счетчика `maxlen`. Обратите внимание, что если `maxlen` равен нулю, широкие символы вообще не будут записаны.

  Эта function возвращает количество _wide characters_ (не _codepoints_), которое должно быть записано, исключая символ нулевого терминатора. Если возвращается число >= `maxlen`, это означает, что выходная string была усечена. Отрицательное return value означает, что произошла ошибка.

  Ссылка на pointer выходной string на элемент format является неопределенным поведением.

  ... список значений, которые будут использоваться со string format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1817)

  Источник: [SDL_stdinc.h:4161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4161) · [SDL_stdinc.h:4193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d68fdac874a7683).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_swprintf](https://wiki.libsdl.org/SDL3/SDL_swprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L8850)

  Преобразуйте integer без знака в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_uitoa`](../../docs/core_catalog/bindings/text.lm2#L8850):**

  ```lm2
  text\sdl\uitoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_itoa
  са: SDL_ultoa
  са: SDL_ulltoa

  </details>

  **Реализация C:** [SDL_string.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1156)

  Источник: [SDL_stdinc.h:3482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3482) · [SDL_stdinc.h:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a733801d82d10395).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_uitoa](https://wiki.libsdl.org/SDL3/SDL_uitoa) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8882)

  Преобразуйте unsigned длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8882):**

  ```lm2
  text\sdl\ulltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_lltoa
  са: SDL_uitoa
  са: SDL_ultoa

  </details>

  **Реализация C:** [SDL_string.c:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1230)

  Источник: [SDL_stdinc.h:3596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3596) · [SDL_stdinc.h:3622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932f2d84567e4f19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ulltoa](https://wiki.libsdl.org/SDL3/SDL_ulltoa) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L8866)

  Преобразуйте unsigned длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ultoa`](../../docs/core_catalog/bindings/text.lm2#L8866):**

  ```lm2
  text\sdl\ultoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ltoa
  са: SDL_uitoa
  са: SDL_ulltoa

  </details>

  **Реализация C:** [SDL_string.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1188)

  Источник: [SDL_stdinc.h:3538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3538) · [SDL_stdinc.h:3564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b6256644deb7a31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ultoa](https://wiki.libsdl.org/SDL3/SDL_ultoa) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8834)

  Это работает точно так же, как vasprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte во вновь выделенной string, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова [`SDL_vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8834):**

  ```lm2
  text\sdl\vasprintf(input_strp input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_asprintf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2434)

  Источник: [SDL_stdinc.h:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4265) · [SDL_stdinc.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d283a1daa3984a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_vasprintf](https://wiki.libsdl.org/SDL3/SDL_vasprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903)

  Это работает точно так же, как vsnprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte, которые необходимо записать, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_vsnprintf`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_snprintf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  NOLINTNEXTLINE(parameter читаемости, не являющийся константой)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_string.c:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1830) · [SDL_string.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2132)

  Источник: [SDL_string.c:2131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L2131) · [SDL_stdinc.h:4195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_184828ed6e1aa903).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_vsnprintf](https://wiki.libsdl.org/SDL3/SDL_vsnprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\vswprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab)

  Это работает точно так же, как vswprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество широких символов, которые следует записать, не считая null terminator-терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_vswprintf`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_swprintf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2355)

  Источник: [SDL_stdinc.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4215) · [SDL_stdinc.h:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5ad8b140ee8bfab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_vswprintf](https://wiki.libsdl.org/SDL3/SDL_vswprintf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L864)

  создать строковое представление int, выделенное из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_itoa`](../../docs/core_catalog/bindings/text.lm2#L864):**

  ```lm2
  text\apr\itoa(input_p input_n)
  ```

  <a id="worked-capi_169b2b30c2c15c0e"></a>
  **Пример на LMX · `apr_itoa`**

  Сохраним адрес, возвращённый `itoa`, и проверим его перед обращением к данным.

  ```lm2
  @char: address text\apr\itoa(p n)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_strings.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-360)

  Источник: [apr_strings.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L295) · [apr_strings.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_169b2b30c2c15c0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L878)

  создать строковое представление длинного объекта, выделенного из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_ltoa`](../../docs/core_catalog/bindings/text.lm2#L878):**

  ```lm2
  text\apr\ltoa(input_p input_n)
  ```

  **Реализация C:** [apr_strings.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-384)

  Источник: [apr_strings.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L303) · [apr_strings.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ba5a73ada0e04b16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\psprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d)

  Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула... argument, используемые при печати данных

  **Результат:** Новая string

  **Форма вызова `apr_psprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_pools.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2351)

  Источник: [apr_strings.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L174) · [apr_strings.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b95e6bb5770b2c3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L797)

  Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула.

  **Результат:** Новая string

  **Форма вызова [`apr_pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L797):**

  ```lm2
  text\apr\pvsprintf(input_p input_fmt input_ap)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1332) · [apr_pools.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2192)

  Источник: [apr_strings.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L164) · [apr_strings.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b2950deafd0f3167).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119)

  Процедура snprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения. ... argument, используемые для заполнения string format.

  **Форма вызова `apr_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_snprintf.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=ru#line-1355)

  Источник: [apr_strings.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L271) · [apr_strings.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_991f4101bce15119).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L283)

  apr_vformatter() — это стандартная процедура форматирования в стиле printf с некоторыми расширениями.

  **Форма вызова [`apr_vformatter`](../../docs/core_catalog/bindings/text.lm2#L283):**

  ```lm2
  text\apr\vformatter(input_flush_func input_c input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширения:

  - %%pA принимает структуру in_addr * и печатает ее как a.b.c.d
  - %%pI принимает apr_sockaddr_t * и печатает его как abcd:port или \[ipv6-address\]:port
  - %%pT принимает apr_os_thread_t * и печатает его в десятичном format ('0' печатается, если !APR_HAS_THREADS)
  - %%pt принимает apr_os_thread_t * и печатает его в шестнадцатеричном format ('0' печатается, если !APR_HAS_THREADS)
  - %%pm принимает apr_status_t * и печатает соответствующую string ошибки (из apr_strerror), соответствующую этому error code.
  - %%pp принимает void * и выводит его в шестнадцатеричном виде
  - %%pB принимает apr_uint32_t * в качестве byte и выводит apr_strfsize
  - %%pF то же, что и выше, но принимает apr_off_t *
  - %%pS то же, что и выше, но принимает apr_size_t *

  %%pA, %%pI, %%pT, %%pp доступны начиная с APR 1.0.0  и далее (и в 0.9.x).
  %%pt доступен только с APR 1.2.0 onwards.
  %%pm, %%pB, %%pF и %%pS доступны только начиная с APR 1.3.0 .

  Хаки %%p предназначены для того, чтобы заставить код предупреждения printf gcc пропустить argument pointer без жалоб.  Это означает, что %%p в стиле ANSI (вывод void * в шестнадцатеричном format) вообще не будет работать должным образом, но это кажется справедливым компромиссом для повышения надежности работы printf-предупреждений.

  Кроме того, apr_vformatter позволяет использовать произвольные method вывода с использованием apr_vformatter_buff и flush_func.

  apr_vformatter_buff имеет два элемента curpos и endpos.
  curpos — это место, куда apr_vformatter будет записывать следующий byte вывода.
  Он продолжает записывать выходные данные в curpos и обновлять curpos до тех пор, пока не будет достигнут конец вывода или пока curpos == endpos (т. е. buffer не заполнится).

  Если достигнут конец вывода, apr_vformatter возвращает количество записанных byte.

  Когда buffer заполнен, вызывается flush_func.  flush_func
  может вернуть -1, чтобы указать, что дальнейший вывод предприниматься не должен, а apr_vformatter немедленно вернет -1.  В противном случае flush_func должен очистить buffer любым подходящим способом, заново apr_pool_t инициализировать curpos и endpos и вернуть 0.

  Обратите внимание, что flush_func вызывается только в результате попытки записи другого byte в curpos, когда curpos >= endpos.  Так, например, возможно, что выходные данные точно соответствуют доступному буферному пространству, что curpos == endpos будет истинным при возврате apr_vformatter.

  apr_vformatter не вызывает какой-либо другой код, он полностью автономен.  Это позволяет вызывающим сторонам делать вещи, которые в противном случае являются "unsafe".  Например, apr_psprintf использует пространство "scratch" в нераспределенном конце блока и фактически не завершает выделение до тех пор, пока не вернется apr_vformatter.  apr_psprintf был бы полностью сломан, если бы apr_vformatter вызывал что-либо, использующее этот же пул.  Аналогично, http_bprintf() использует пространство "scratch" в конце своего output buffer и фактически не замечает, что это пространство используется, пока ему не придется очистить buffer или пока apr_vformatter не вернется.

  </details>

  **Реализация C:** [apr_snprintf.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=ru#line-682)

  Источник: [apr_lib.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L102) · [apr_lib.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c4088f2b6183da14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L948)

  Процедура vsnprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения.

  **Форма вызова [`apr_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L948):**

  ```lm2
  text\apr\vsnprintf(input_buf input_len input_format input_ap)
  ```

  **Реализация C:** [apr_snprintf.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=ru#line-1387)

  Источник: [apr_strings.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L283) · [apr_strings.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_85f9c69ce458b4d0).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\bprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15)

  **Форма вызова `gb_bprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8216)

  Источник: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a4bd26179e4e6f15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_bprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3540)

  **Форма вызова [`gb_bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3540):**

  ```lm2
  text\gb\bprintf_va(input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8252)

  Источник: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_184b8d38dc4d0146).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_bprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

- [`text\fprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726)

  **Форма вызова `gb_fprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8207)

  Источник: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7948c4b2f5180726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3776)

  **Форма вызова [`gb_fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3776):**

  ```lm2
  text\gb\fprintf_va(input_f input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8244)

  Источник: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8e819d5b3dbe4a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_fprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

- [`text\printf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87)

  /////////////////////////////////////////////////////////////

  **Форма вызова `gb_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Печать

  </details>

  **Реализация в заголовке:** [gb.h:8188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8188)

  Источник: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe8b9f640540bb87).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

- [`text\printf_err`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d)

  **Форма вызова `gb_printf_err`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8198)

  Источник: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fb6e0e7cad74521d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf_err](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3523)

  **Форма вызова [`gb_printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3523):**

  ```lm2
  text\gb\printf_err_va(input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8240)

  Источник: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7b0847eb18b859d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf_err_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L3529)

  **Форма вызова [`gb_printf_va`](../../docs/core_catalog/bindings/text.lm2#L3529):**

  ```lm2
  text\gb\printf_va(input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8236)

  Источник: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fead2e0709cc710a).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_printf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

- [`text\gb\snprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca)

  **Форма вызова `gb_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8225)

  Источник: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_74ffa131aa7d55ca).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_snprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3762)

  **Форма вызова [`gb_snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3762):**

  ```lm2
  text\gb\snprintf_va(input_str input_n input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8461)

  Источник: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dcc9df44a241286a).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_snprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9506)

  **Форма вызова [`stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9506):**

  ```lm2
  text\stb\stbsp_set_separators(input_comma input_period)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-274)

  Источник: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214) · [stb_sprintf.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c2548970fa8dcf88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b)

  **Форма вызова `stbsp_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [stb_sprintf.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1460)

  Источник: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211) · [stb_sprintf.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_756a3c9aeecce38b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111)

  **Форма вызова `stbsp_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [stb_sprintf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1376)

  Источник: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210) · [stb_sprintf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_92920780d2264111).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9554)

  **Форма вызова [`stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9554):**

  ```lm2
  text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1430)

  Источник: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209) · [stb_sprintf.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4f546e3a07ae66df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9538)

  **Форма вызова [`stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9538):**

  ```lm2
  text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1472)

  Источник: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208) · [stb_sprintf.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_559c22560b0d2966).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9524)

  **Форма вызова [`stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9524):**

  ```lm2
  text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-349)

  Источник: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213) · [stb_sprintf.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c77a61bc6bff860e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="purpose-encoding"></a>
## Кодировки и Unicode

UTF-8 представляет кодовую точку одним или несколькими байтами. Функции обхода, длины и копирования различают эти единицы; перед изменением строки проверяют доступную ёмкость в байтах.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8, кодовая точка или строка назначения. Out_codepoint принимает декодированный символ, replacement задаёт символ/строку замены. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3602)

  **Форма вызова [`gb_string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3602):**

  ```lm2
  text\gb\string_append_rune(input_str input_r)
  ```

  **Реализация в заголовке:** [gb.h:6616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6616)

  Источник: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0b53356c53fb5f1f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_string_append_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L12030)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра.

  **Форма вызова [`utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L12030):**

  ```lm2
  text\utf8\utf8casecmp(input_src1 input_src2)
  ```

  **Реализация в заголовке:** [utf8.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-322)

  Источник: [utf8.h:133](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L133) · [utf8.h:136](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_e6711380456bad58).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8casecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L12011)

  Положение иглы string utf8 в стоге сена string utf8, без учета регистра.

  **Форма вызова [`utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L12011):**

  ```lm2
  text\utf8\utf8casestr(input_haystack input_needle)
  ```

  **Реализация в заголовке:** [utf8.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-997)

  Источник: [utf8.h:238](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L238) · [utf8.h:241](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_232a6c001a15f2c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8casestr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L11965)

  Добавьте string utf8 src к string utf8 dst.

  **Форма вызова [`utf8cat`](../../docs/core_catalog/bindings/text.lm2#L11965):**

  ```lm2
  text\utf8\utf8cat(input_dst input_src)
  ```

  **Реализация в заголовке:** [utf8.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-352)

  Источник: [utf8.h:138](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L138) · [utf8.h:140](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_2906612735113e7f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11952)

  Запишите кодовую точку в данную string и верните адрес в следующее место после записанной кодовой точки. Передайте количество byte, оставшихся в buffer, в n. Если для кодовой точки недостаточно места, эта function возвращает значение null.

  **Форма вызова [`utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11952):**

  ```lm2
  text\utf8\utf8catcodepoint(input_str input_chr input_n)
  ```

  **Реализация в заголовке:** [utf8.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1265)

  Источник: [utf8.h:270](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L270) · [utf8.h:275](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_4a78281581f3d204).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8catcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L11905)

  Найдите первое совпадение кодовой точки utf8 chr в string utf8 src.

  **Форма вызова [`utf8chr`](../../docs/core_catalog/bindings/text.lm2#L11905):**

  ```lm2
  text\utf8\utf8chr(input_src input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-371)

  Источник: [utf8.h:142](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L142) · [utf8.h:144](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_886733e3c7c58baf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8chr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L12037)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно.

  **Форма вызова [`utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L12037):**

  ```lm2
  text\utf8\utf8cmp(input_src1 input_src2)
  ```

  **Реализация в заголовке:** [utf8.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-412)

  Источник: [utf8.h:146](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L146) · [utf8.h:148](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_35d7f1dc07c470be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L11782)

  Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес следующего кодового знака utf8 после текущего в str.

  **Форма вызова [`utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L11782):**

  ```lm2
  text\utf8\utf8codepoint(input_str input_out_codepoint)
  ```

  **Реализация в заголовке:** [utf8.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1212)

  Источник: [utf8.h:257](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L257) · [utf8.h:260](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_39a4a737ac469144).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8codepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

  <a id="scenario-data_utf8_walk"></a>
  **Пройти строку по кодовым точкам**

  Буква A, греческая омега и смайлик занимают разное число байтов в UTF-8. Декодер возвращает адрес следующей кодовой точки, поэтому вручную вычислять длину каждого символа не нужно.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Walk:
      return: int
      run:
          []char: cursorBytes "AΩ🙂\0"
          @text\utf8\const_utf8_int8_t: cursor @cursorBytes[0]
          text\utf8\utf8_int32_t: codepoint 0
          Standard\assert(text\utf8valid(cursor) = 0)
          cursor := text\utf8codepoint(cursor, @codepoint)
          Standard\assert(codepoint = 0x41)
          cursor := text\utf8codepoint(cursor, @codepoint)
          Standard\assert(codepoint = 0x3A9)
          cursor := text\utf8codepoint(cursor, @codepoint)
          Standard\assert(codepoint = 0x1F642 && cursor[0] = 0)
          Standard\puts("U+0041 U+03A9 U+1F642")
          return: 0
  ```

  Последовательно получаем U+0041, U+03A9 и U+1F642, после чего указатель достигает завершающего нуля. Строка при обходе не изменяется.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.lm3&lang=ru&ref=main#line-1)

- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L12107)

  Вычисляет размер следующего кода utf8 в str.

  **Форма вызова [`utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L12107):**

  ```lm2
  text\utf8\utf8codepointcalcsize(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1237)

  Источник: [utf8.h:263](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L263) · [utf8.h:265](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_ccb68f0c180bb2ef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8codepointcalcsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L12186)

  Возвращает размер заданной кодовой точки в byte.

  **Форма вызова [`utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L12186):**

  ```lm2
  text\utf8\utf8codepointsize(input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1253)

  Источник: [utf8.h:267](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L267) · [utf8.h:268](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_53f1a42c1a9d876a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8codepointsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

- [`text\utf8coll`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e)

  **Форма вызова `utf8coll`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [utf8.h:429](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_54e0658770c43c1e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8coll](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L11972)

  Скопируйте string utf8 src в memory, выделенную в dst.

  **Форма вызова [`utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L11972):**

  ```lm2
  text\utf8\utf8cpy(input_dst input_src)
  ```

  **Реализация в заголовке:** [utf8.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-432)

  Источник: [utf8.h:151](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L151) · [utf8.h:153](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_fac68830b9d34f04).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L12063)

  Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8, а не из отклоненной string utf8.

  **Форма вызова [`utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L12063):**

  ```lm2
  text\utf8\utf8cspn(input_src input_reject)
  ```

  **Реализация в заголовке:** [utf8.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-448)

  Источник: [utf8.h:155](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L155) · [utf8.h:158](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_635fb3bca4c57100).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cspn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L12074)

  Дублируйте string utf8 src, получив ее размер, выделив новый buffer, скопировав данные, и вернув его. Или 0, если malloc не удалось.

  **Форма вызова [`utf8dup`](../../docs/core_catalog/bindings/text.lm2#L12074):**

  ```lm2
  text\utf8\utf8dup(input_src)
  ```

  **Реализация в заголовке:** [utf8.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-499)

  Источник: [utf8.h:160](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L160) · [utf8.h:162](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_02dc4a6cd8914159).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8dup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L11921)

  Дублируйте string utf8 src, получив ее размер, вызвав alloc_func_ptr для копирования данных в новый buffer и вернув его. Или 0, если alloc_func_ptr вернул ноль.

  **Форма вызова [`utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L11921):**

  ```lm2
  text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
  ```

  **Реализация в заголовке:** [utf8.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-503)

  Источник: [utf8.h:301](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L301) · [utf8.h:304](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_bf9266591a899e9c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8dup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

- [`text\utf8fry`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f)

  **Форма вызова `utf8fry`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [utf8.h:540](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_dc43988428ce0c5f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8fry](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L12170)

  Возвращает 1, если заданный символ в нижнем регистре, или 0, если это не так.

  **Форма вызова [`utf8islower`](../../docs/core_catalog/bindings/text.lm2#L12170):**

  ```lm2
  text\utf8\utf8islower(input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1309)

  Источник: [utf8.h:277](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L277) · [utf8.h:278](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6cdf68dd97272057).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8islower](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L12176)

  Возвращает 1, если заданный символ в верхнем регистре, или 0, если это не так.

  **Форма вызова [`utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L12176):**

  ```lm2
  text\utf8\utf8isupper(input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1313)

  Источник: [utf8.h:280](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L280) · [utf8.h:281](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_b5e22c2dc6c171c2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8isupper](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L12117)

  Количество кодовых точек utf8 в string utf8 str, исключая нулевой завершающий byte.

  **Форма вызова [`utf8len`](../../docs/core_catalog/bindings/text.lm2#L12117):**

  ```lm2
  text\utf8\utf8len(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-542)

  Источник: [utf8.h:164](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L164) · [utf8.h:166](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_4fda53d8fdb7c33c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8len](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

  <a id="scenario-data_utf8_lengths"></a>
  **Различить число символов и байтов UTF-8**

  Сначала проверим корректность UTF-8, затем измерим строку двумя способами. Число кодовых точек нужно для обхода Unicode, а число байтов — для размера буфера.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Lengths:
      return: int
      run:
          []char: inputBytes "Привет, LMX!\0"
          @text\utf8\const_utf8_int8_t: input @inputBytes[0]
          Standard\assert(text\utf8valid(input) = 0)
          size_t: characters text\utf8len(input)
          size_t: bytes text\utf8size_lazy(input)
          Standard\assert(characters = 12 && bytes = 18)
          Standard\assert(characters = 12 && bytes = 18)
          Standard\puts("code points: 12, bytes: 18")
          return: 0
  ```

  Привет, LMX! содержит 12 кодовых точек и занимает 18 байт без завершающего нуля. В этом примере каждая кодовая точка соответствует отдельному видимому символу.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.lm3&lang=ru&ref=main#line-1)

- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L12243)

  Преобразуйте данную string во все кодовые точки нижнего регистра.

  **Форма вызова [`utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L12243):**

  ```lm2
  text\utf8\utf8lwr(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1317)

  Источник: [utf8.h:283](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L283) · [utf8.h:284](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_0e0831e3724ca341).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8lwr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

  <a id="scenario-data_utf8_case"></a>
  **Сравнить и привести регистр Unicode**

  Сначала сравним две кириллические строки без учёта регистра. Для изменения регистра создадим отдельную копию: исходная строковая константа остаётся только для чтения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Case:
      return: int
      run:
          []char: upperWord "ПРИВЕТ\0"
          []char: lowerWord "привет\0"
          @text\utf8\utf8_int8_t: lower text\utf8dup(@upperWord[0])
          Standard\assert(lower != 0)
          Standard\assert(text\utf8casecmp(@upperWord[0], @lowerWord[0]) = 0)
          text\utf8lwr(lower)
          Standard\assert(text\utf8cmp(lower, @lowerWord[0]) = 0)
          Standard\puts(lower)
          Standard\free(lower)
          return: 0
  ```

  ПРИВЕТ и привет равны при таком сравнении. Копия после приведения к нижнему регистру содержит привет; после вывода освобождаем её.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.lm3&lang=ru&ref=main#line-1)

- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12196)

  Если возможно, используйте строчные буквы кода.

  **Форма вызова [`utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12196):**

  ```lm2
  text\utf8\utf8lwrcodepoint(input_cp)
  ```

  **Реализация в заголовке:** [utf8.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1351)

  Источник: [utf8.h:289](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L289) · [utf8.h:290](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_e81d3fcc84c908a8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8lwrcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L11935)

  Учитывая string с нулевым завершением, делает string допустимой, заменяя недопустимые кодовые точки заменой 1-byte. В случае успеха возвращает 0.

  **Форма вызова [`utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L11935):**

  ```lm2
  text\utf8\utf8makevalid(input_str input_replacement)
  ```

  **Реализация в заголовке:** [utf8.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1146)

  Источник: [utf8.h:252](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L252) · [utf8.h:254](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_972e0758a5a5fff8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8makevalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11819)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра. Проверка не более n byte каждой string utf8.

  **Форма вызова [`utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11819):**

  ```lm2
  text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
  ```

  **Реализация в заголовке:** [utf8.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-576)

  Источник: [utf8.h:172](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L172) · [utf8.h:176](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_d41ec3b26ed672ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncasecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L11988)

  Добавьте string utf8 src к string utf8 dst, записав не более n+1 byte. Может создать недопустимую string utf8, если n находится на середине кодовой точки utf8.

  **Форма вызова [`utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L11988):**

  ```lm2
  text\utf8\utf8ncat(input_dst input_src input_n)
  ```

  **Реализация в заголовке:** [utf8.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-650)

  Источник: [utf8.h:178](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L178) · [utf8.h:182](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_9ffd9125ac9cdca7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L11828)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно. Проверка не более n byte каждой string utf8.

  **Форма вызова [`utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L11828):**

  ```lm2
  text\utf8\utf8ncmp(input_src1 input_src2 input_n)
  ```

  **Реализация в заголовке:** [utf8.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-671)

  Источник: [utf8.h:185](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L185) · [utf8.h:189](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_cde14fea8273125d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L11998)

  Скопируйте string utf8 src в memory, выделенную в dst. Копирует не более n byte. Если n попадает в кодовую точку utf8 или если в dst недостаточно места для нулевого терминатора, последняя string будет обрезана, чтобы сохранить валидность utf8.

  **Форма вызова [`utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L11998):**

  ```lm2
  text\utf8\utf8ncpy(input_dst input_src input_n)
  ```

  **Реализация в заголовке:** [utf8.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-688)

  Источник: [utf8.h:191](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L191) · [utf8.h:198](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_aec90389b03506c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L11842)

  Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

  **Форма вызова [`utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L11842):**

  ```lm2
  text\utf8\utf8ndup(input_src input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает новую string в случае успеха, в противном случае — 0.

  </details>

  **Реализация в заголовке:** [utf8.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-725)

  Источник: [utf8.h:201](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L201) · [utf8.h:205](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6b3da43c17b9d43c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ndup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L11892)

  Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

  **Форма вызова [`utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L11892):**

  ```lm2
  text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает новую string в случае успеха, в противном случае — 0.

  </details>

  **Реализация в заголовке:** [utf8.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-729)

  Источник: [utf8.h:309](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L309) · [utf8.h:313](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_f049d65b26e393db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ndup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L11866)

  Аналогично utf8len, за исключением того, что просматривается не более n byte src.

  **Форма вызова [`utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L11866):**

  ```lm2
  text\utf8\utf8nlen(input_str input_n)
  ```

  **Реализация в заголовке:** [utf8.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-546)

  Источник: [utf8.h:168](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L168) · [utf8.h:169](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_c987edc43b55b993).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8nlen](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L11874)

  Аналогично utf8size, за исключением того, что просматривается не более n byte src и исключается нулевой завершающий byte.

  **Форма вызова [`utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L11874):**

  ```lm2
  text\utf8\utf8nsize_lazy(input_str input_n)
  ```

  **Реализация в заголовке:** [utf8.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-900)

  Источник: [utf8.h:224](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L224) · [utf8.h:227](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_b5f9fa92914e7c0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8nsize_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L11854)

  Аналогично utf8valid, за исключением того, что просматривается не более n byte src.

  **Форма вызова [`utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L11854):**

  ```lm2
  text\utf8\utf8nvalid(input_str input_n)
  ```

  **Реализация в заголовке:** [utf8.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1047)

  Источник: [utf8.h:248](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L248) · [utf8.h:250](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_1b75e8745ea98eec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8nvalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L12087)

  Находит в utf8 string str первое вхождение любого byte из utf8 string accept, либо возвращает 0, если совпадений нет.

  **Форма вызова [`utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L12087):**

  ```lm2
  text\utf8\utf8pbrk(input_str input_accept)
  ```

  **Реализация в заголовке:** [utf8.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-844)

  Источник: [utf8.h:207](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L207) · [utf8.h:210](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6d5a7259e943a550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8pbrk](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L11803)

  Найдите последнее совпадение кодовой точки utf8 chr в string utf8 src.

  **Форма вызова [`utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L11803):**

  ```lm2
  text\utf8\utf8rchr(input_src input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-772)

  Источник: [utf8.h:212](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L212) · [utf8.h:214](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_8fd7400b89d99c6b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8rchr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11790)

  Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес предыдущего кодового знака utf8 перед текущим в str.

  **Форма вызова [`utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11790):**

  ```lm2
  text\utf8\utf8rcodepoint(input_str input_out_codepoint)
  ```

  **Реализация в заголовке:** [utf8.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1678)

  Источник: [utf8.h:295](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L295) · [utf8.h:298](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_7f0cca0d23648775).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8rcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L12123)

  Количество byte в string utf8 str, включая нулевой завершающий byte.

  **Форма вызова [`utf8size`](../../docs/core_catalog/bindings/text.lm2#L12123):**

  ```lm2
  text\utf8\utf8size(input_str)
  ```

  <a id="worked-capi_c88f69cfeff3c4d1"></a>
  **Пример на LMX · `utf8size`**

  Соберём входные данные для `utf8size` в одном описании метода.

  ```lm2
  ReadUtf8size:
      @text\utf8\const_utf8_int8_t: str
      return: text\utf8\utf8_nonnull_utf8_pure_size_t
      run:
          return: text\utf8\utf8size(str)
  ```

  При вызове `run` получим значение типа `utf8_nonnull_utf8_pure_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [utf8.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-892)

  Источник: [utf8.h:216](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L216) · [utf8.h:218](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_c88f69cfeff3c4d1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8size](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L12129)

  Аналогично utf8size, за исключением того, что нулевой завершающий byte исключается.

  **Форма вызова [`utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L12129):**

  ```lm2
  text\utf8\utf8size_lazy(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-896)

  Источник: [utf8.h:220](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L220) · [utf8.h:222](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_1cdde520273e7e30).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8size_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L12050)

  Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8 из string utf8 Accept.

  **Форма вызова [`utf8spn`](../../docs/core_catalog/bindings/text.lm2#L12050):**

  ```lm2
  text\utf8\utf8spn(input_src input_accept)
  ```

  **Реализация в заголовке:** [utf8.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-908)

  Источник: [utf8.h:229](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L229) · [utf8.h:232](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_2ac0db37a43cd112).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8spn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L12018)

  Положение иглы string utf8 в стоге сена string utf8.

  **Форма вызова [`utf8str`](../../docs/core_catalog/bindings/text.lm2#L12018):**

  ```lm2
  text\utf8\utf8str(input_haystack input_needle)
  ```

  **Реализация в заголовке:** [utf8.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-962)

  Источник: [utf8.h:234](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L234) · [utf8.h:236](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_f4cc4fb5c2d48869).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8str](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L12249)

  Преобразуйте данную string во все кодовые точки в верхнем регистре.

  **Форма вызова [`utf8upr`](../../docs/core_catalog/bindings/text.lm2#L12249):**

  ```lm2
  text\utf8\utf8upr(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1334)

  Источник: [utf8.h:286](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L286) · [utf8.h:287](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_7e21b60a12aeec03).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8upr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12202)

  Если возможно, используйте верхний регистр кода.

  **Форма вызова [`utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12202):**

  ```lm2
  text\utf8\utf8uprcodepoint(input_cp)
  ```

  **Реализация в заголовке:** [utf8.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1514)

  Источник: [utf8.h:292](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L292) · [utf8.h:293](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6a51423fc7c61027).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8uprcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L12097)

  Возвращайте 0 в случае успеха или позицию недопустимого кода utf8 в случае неудачи.

  **Форма вызова [`utf8valid`](../../docs/core_catalog/bindings/text.lm2#L12097):**

  ```lm2
  text\utf8\utf8valid(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1043)

  Источник: [utf8.h:243](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L243) · [utf8.h:246](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_35a450c3f204b811).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8valid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

<a id="example-capi_53f1a42c1a9d876a"></a>
### Пример на LMX · `utf8codepointsize`

Найдём размер строки UTF-8 из одного знака евро. Его номер в Unicode равен `U+20AC`.

```lm2
EuroSignStorage:
    return: size_t
    run:
        text\utf8\utf8_int32_t: codePoint 0x20AC
        size_t: bytes text\utf8\utf8codepointsize(codePoint)
        return: bytes + 1
```

Знак занимает 3 байта. Если строка должна заканчиваться нулём, для неё нужно 4 байта.

[`utf8codepointsize`](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_53f1a42c1a9d876a) · [Исходные данные](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L61)

**Практические примеры**

- [Сравнить и привести регистр Unicode](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#scenario-data_utf8_case)
- [Различить число символов и байтов UTF-8](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#scenario-data_utf8_lengths)
- [Пройти строку по кодовым точкам](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#scenario-data_utf8_walk)
